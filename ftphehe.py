import ftplib
import os
from urllib.parse import urlparse
import threading

def download_ftp_dir(ftp, path, local_path):
    """Recursively download all files and directories from the FTP server"""
    try:
        ftp.cwd(path)
    except ftplib.error_perm:
        return

    os.makedirs(local_path, exist_ok=True)
    items = ftp.nlst()  # list files/directories

    for item in items:
        try:
            # Try to change directory (if succeeds, it's a folder)
            ftp.cwd(item)
            ftp.cwd("..")  # go back
            download_ftp_dir(ftp, f"{path}/{item}", os.path.join(local_path, item))
        except ftplib.error_perm:
            # It's a file, download it
            local_file = os.path.join(local_path, item)
            with open(local_file, "wb") as f:
                ftp.retrbinary(f"RETR {item}", f.write)
            print(f"Downloaded {local_file}")
def handle_server(ftp_server):
    try:
        folder_name = urlparse(f"ftp://{ftp_server}").hostname.replace(":", "_")
        os.makedirs(folder_name, exist_ok=True)
        ftp = ftplib.FTP(ftp_server, timeout=10)
        ftp.login()  # anonymous login
        print(f"Connected to {ftp_server} as anonymous")
        download_ftp_dir(ftp, ".", folder_name)
        ftp.quit()
        print(f"All files saved in folder: {folder_name}")
    except Exception as e:
        print(f"Failed {ftp_server}: {e}")

with open("ips.txt", "r") as f:
    for line in f:
        ftp_server = line.strip()
        if not ftp_server:
            continue
        threading.Thread(target=handle_server, args=(ftp_server,)).start()


