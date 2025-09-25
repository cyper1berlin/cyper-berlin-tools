# ============================================================
# Simple Port Scanner | سكانر بورتات بسيط
# ============================================================
# EN: This script scans a list or range of ports on a target IP/hostname.
# AR: السكريبت ده بيفحص لستة أو رينج بورتات على عنوان IP أو اسم مضيف.
# IMPORTANT: Use only on systems you own or have permission to test.
# مهم: استخدمه فقط على أجهزة انت مالكها أو مع إذن صاحبها.
# ============================================================

import socket       # EN: networking sockets | AR: سوكت للشبكات
import threading    # EN: for parallel scanning (speed) | AR: لتسريع الفحص بالخيوط
import time         # EN: timing utilities | AR: لإدارة الوقت والتأخير

# ------------------------------------------------------------
# EN: Worker function - tries to connect to (ip, port)
# AR: دالة تعمل محاولة اتصال بالـ (IP, port)
# ------------------------------------------------------------
def scan_port(ip, port, timeout=1):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # EN: TCP socket | AR: سوكت تي سي بي
        sock.settimeout(timeout)
        result = sock.connect_ex((ip, port))  # EN: returns 0 on success | AR: بيرجع 0 لو البورت مفتوح
        sock.close()
        return result == 0
    except Exception:
        return False

# ------------------------------------------------------------
# EN: Thread worker to scan a single port and record result
# AR: عامل للخيوط يفحص بورت واحد ويسجل النتيجة
# ------------------------------------------------------------
def worker(ip, port, results, timeout):
    is_open = scan_port(ip, port, timeout)
    status = "OPEN" if is_open else "CLOSED"
    # store tuple (port, status)
    results.append((port, status))

# ------------------------------------------------------------
# EN: Main scanning function
# AR: الدالة الرئيسية للفحص (تدعم رينج أو لستة بورتات)
# ------------------------------------------------------------
def run_scan(target, ports, timeout=1, threads=50):
    results = []
    thread_list = []

    # create threads for each port
    for port in ports:
        t = threading.Thread(target=worker, args=(target, port, results, timeout))
        thread_list.append(t)
        t.start()

        # limit active threads to avoid overload
        while threading.active_count() > threads:
            time.sleep(0.01)

    # wait for all threads to finish
    for t in thread_list:
        t.join()

    # sort results by port number
    results.sort(key=lambda x: x[0])
    return results

# ------------------------------------------------------------
# EN: Utility to parse port range like 20-80 or list like 22,80,443
# AR: دالة صغيرة لتحويل نص رينج أو لستة لبورتات فعلية
# ------------------------------------------------------------
def parse_ports(port_input):
    ports = set()
    parts = port_input.split(",")
    for part in parts:
        part = part.strip()
        if "-" in part:
            a, b = part.split("-")
            a = int(a.strip())
            b = int(b.strip())
            for p in range(a, b+1):
                ports.add(p)
        else:
            if part:
                ports.add(int(part))
    return sorted(list(ports))

# ------------------------------------------------------------
# EN: Save results to a text file
# AR: حفظ النتائج في ملف نصي
# ------------------------------------------------------------
def save_results(target, results, filename="scan_results.txt"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"Port Scan Results for {target}\n")
        f.write("="*40 + "\n\n")
        for port, status in results:
            f.write(f"Port {port}: {status}\n")
    print(f"Results saved to {filename}")

# ------------------------------------------------------------
# EN: Main program entry
# AR: بداية تشغيل البرنامج
# ------------------------------------------------------------
if __name__ == "__main__":
    print("Simple Port Scanner - Cyper Berlin")
    target = input("Enter target IP or hostname (e.g., 127.0.0.1): ").strip()
    print("Enter ports to scan. Examples:")
    print(" - Single ports: 22,80,443")
    print(" - Range: 20-25")
    print(" - Mixed: 21,22,80-90")
    port_input = input("Ports: ").strip()
    try:
        ports = parse_ports(port_input)
    except ValueError:
        print("Invalid port input. Exiting.")
        exit(1)

    timeout_input = input("Timeout (seconds, default 1): ").strip()
    timeout = float(timeout_input) if timeout_input else 1.0

    threads_input = input("Max threads (default 50): ").strip()
    threads = int(threads_input) if threads_input else 50

    print(f"Scanning {target} on {len(ports)} ports ...")
    start_time = time.time()
    results = run_scan(target, ports, timeout=timeout, threads=threads)
    elapsed = time.time() - start_time

    # print results to console
    for port, status in results:
        emoji = "✅" if status == "OPEN" else "❌"
        print(f"Port {port}: {status} {emoji}")

    print(f"Scan finished in {elapsed:.2f} seconds.")
    save_results(target, results)
