# -*- coding: utf-8 -*-
"""
CivicSense AI - Headless Chrome CDP Genuine Screenshot Capturer
Logs into http://127.0.0.1:5000 using valid test accounts via the real web forms
and captures genuine screenshots of all authenticated and interactive pages.
"""

import os
import sys
import time
import json
import base64
import socket
import struct
import subprocess
import urllib.request
from pathlib import Path

BASE_DIR = Path(r"C:\Users\prath\OneDrive\Desktop\project\CivicSense_AI")
OUT_DIR = BASE_DIR / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

class SimpleCDP:
    def __init__(self, ws_url):
        rest = ws_url.replace("ws://", "")
        host_port, path = rest.split("/", 1)
        host, port = host_port.split(":")
        self.sock = socket.create_connection((host, int(port)), timeout=15)
        key = base64.b64encode(os.urandom(16)).decode()
        req = (
            f"GET /{path} HTTP/1.1\r\n"
            f"Host: {host_port}\r\n"
            f"Upgrade: websocket\r\n"
            f"Connection: Upgrade\r\n"
            f"Sec-WebSocket-Key: {key}\r\n"
            f"Sec-WebSocket-Version: 13\r\n\r\n"
        )
        self.sock.sendall(req.encode())
        buf = b""
        while b"\r\n\r\n" not in buf:
            buf += self.sock.recv(4096)
        self.msg_id = 1

    def send_frame(self, text):
        data = text.encode("utf-8")
        frame = bytearray([0x81])
        length = len(data)
        mask = os.urandom(4)
        if length <= 125:
            frame.append(0x80 | length)
        elif length <= 65535:
            frame.append(0x80 | 126)
            frame.extend(struct.pack("!H", length))
        else:
            frame.append(0x80 | 127)
            frame.extend(struct.pack("!Q", length))
        frame.extend(mask)
        masked = bytearray(b ^ mask[i % 4] for i, b in enumerate(data))
        frame.extend(masked)
        self.sock.sendall(bytes(frame))

    def recv_exact(self, n):
        buf = b""
        while len(buf) < n:
            chunk = self.sock.recv(n - len(buf))
            if not chunk:
                raise ConnectionError("WebSocket closed")
            buf += chunk
        return buf

    def recv_frame(self):
        while True:
            b1, b2 = self.recv_exact(2)
            opcode = b1 & 0x0F
            masked = b2 & 0x80
            length = b2 & 0x7F
            if length == 126:
                length = struct.unpack("!H", self.recv_exact(2))[0]
            elif length == 127:
                length = struct.unpack("!Q", self.recv_exact(8))[0]
            if masked:
                mask = self.recv_exact(4)
            payload = self.recv_exact(length)
            if masked:
                payload = bytes(b ^ mask[i % 4] for i, b in enumerate(payload))
            if opcode == 0x8:
                raise ConnectionError("Close frame")
            if opcode == 0x9:
                continue
            return payload.decode("utf-8", errors="ignore")

    def call(self, method, params=None):
        mid = self.msg_id
        self.msg_id += 1
        payload = json.dumps({"id": mid, "method": method, "params": params or {}})
        self.send_frame(payload)
        while True:
            resp_str = self.recv_frame()
            resp = json.loads(resp_str)
            if resp.get("id") == mid:
                return resp.get("result", {})

    def close(self):
        self.sock.close()

def capture():
    proc = subprocess.Popen([
        CHROME_PATH,
        "--headless=new",
        "--disable-gpu",
        "--remote-debugging-port=9222",
        "--window-size=1280,800"
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    time.sleep(2.5)
    try:
        req = urllib.request.Request("http://127.0.0.1:9222/json/new?about:blank", method="PUT")
        try:
            resp = urllib.request.urlopen(req)
        except Exception:
            resp = urllib.request.urlopen("http://127.0.0.1:9222/json/new?about:blank")
        tab = json.loads(resp.read().decode())
        ws_url = tab["webSocketDebuggerUrl"]
        
        cdp = SimpleCDP(ws_url)
        cdp.call("Page.enable")
        cdp.call("Emulation.setDeviceMetricsOverride", {
            "width": 1280, "height": 800, "deviceScaleFactor": 1, "mobile": False
        })

        def snap(filename, wait_sec=2.0):
            time.sleep(wait_sec)
            res = cdp.call("Page.captureScreenshot", {"format": "png"})
            img_data = base64.b64decode(res["data"])
            out_path = OUT_DIR / filename
            with open(out_path, "wb") as f:
                f.write(img_data)
            print(f"Captured {filename} ({len(img_data)} bytes)")

        # 1. Authenticate as Citizen via real /citizen/login form
        cdp.call("Page.navigate", {"url": "http://127.0.0.1:5000/citizen/login"})
        time.sleep(1.5)
        cdp.call("Runtime.evaluate", {"expression": """
            document.querySelector('input[name="email"]').value = 'test_citizen_p4@civicsense.local';
            document.querySelector('input[name="password"]').value = 'CitizenPassword123!';
            document.querySelector('form').submit();
        """})
        time.sleep(2.0)

        # Fig 6.3: Citizen Dashboard
        cdp.call("Page.navigate", {"url": "http://127.0.0.1:5000/citizen/my-complaints"})
        snap("fig_6_3_citizen_dashboard.png", 2.0)

        # Fig 6.4: Complaint Submission Page
        cdp.call("Page.navigate", {"url": "http://127.0.0.1:5000/citizen/submit-complaint"})
        snap("fig_6_4_submit_complaint.png", 2.0)

        # Fig 6.5: AI Pre-submission Analysis
        cdp.call("Runtime.evaluate", {"expression": """
            const titleEl = document.querySelector('input[name="title"], #title');
            const descEl = document.querySelector('textarea[name="description"], #description');
            if (titleEl) titleEl.value = 'Deep pothole near Koramangala 4th Block junction';
            if (descEl) {
                descEl.value = 'Huge crater pothole on main road near Koramangala 4th Block causing traffic slowdown and two-wheeler accidents.';
                descEl.dispatchEvent(new Event('input', {bubbles: true}));
                descEl.dispatchEvent(new Event('change', {bubbles: true}));
            }
            const analyzeBtn = document.querySelector('#analyzeBtn, button[onclick*="analyze"], .btn-analyze, #btnAnalyze');
            if (analyzeBtn) analyzeBtn.click();
        """})
        snap("fig_6_5_ai_analysis.png", 2.5)

        # Fig 6.6: Scroll to Image Upload / Analysis section
        cdp.call("Runtime.evaluate", {"expression": "window.scrollTo(0, 450);"})
        snap("fig_6_6_image_analysis.png", 1.5)

        # 2. Logout and Authenticate as Officer via real /login form
        cdp.call("Page.navigate", {"url": "http://127.0.0.1:5000/logout"})
        time.sleep(1.0)
        cdp.call("Page.navigate", {"url": "http://127.0.0.1:5000/login"})
        time.sleep(1.5)
        cdp.call("Runtime.evaluate", {"expression": """
            const uEl = document.querySelector('input[name="username"], input[name="email"]');
            if (uEl) uEl.value = 'test_officer_p4@civicsense.local';
            document.querySelector('input[name="password"]').value = 'OfficerPassword123!';
            document.querySelector('form').submit();
        """})
        time.sleep(2.5)

        # Fig 6.8: Admin Dashboard
        cdp.call("Page.navigate", {"url": "http://127.0.0.1:5000/dashboard"})
        snap("fig_6_8_admin_dashboard.png", 3.0)

        # Fig 6.9: Officer Complaint Management
        cdp.call("Page.navigate", {"url": "http://127.0.0.1:5000/admin/complaints"})
        snap("fig_6_9_admin_complaints.png", 2.5)

        # Fig 6.10: Explainable AI Inspection Panel
        cdp.call("Runtime.evaluate", {"expression": """
            const xaiBtn = document.querySelector('button[onclick*="explain"], .btn-xai, button[onclick*="XAI"], button[onclick*="loadXAI"]');
            if (xaiBtn) xaiBtn.click();
        """})
        snap("fig_6_10_xai_panel.png", 2.5)

        cdp.close()
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=3)
        except Exception:
            proc.kill()

if __name__ == "__main__":
    capture()
