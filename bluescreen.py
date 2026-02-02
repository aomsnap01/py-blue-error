import tkinter as tk
import random
import qrcode # ต้อง install
from PIL import Image, ImageTk # ต้อง install (มาจาก library ชื่อ pillow)

class BlueScreenPrank:
    def __init__(self, root):
        self.root = root
        self.root.title("Prank Controller")
        self.root.geometry("300x200")
        
        # --- ใส่ลิงก์คลิปมีมของคุณตรงนี้ ---
        self.meme_link = "https://youtu.be/aXzELDcyIKs?si=p5kCMCV2ZhbkDCJS" 
        # --------------------------------
        
        # ตัวแปรสถานะ
        self.esc_count = 0
        self.percentage = 0
        
        # สร้างปุ่ม Start สำหรับเริ่มแกล้ง
        self.start_frame = tk.Frame(self.root)
        self.start_frame.pack(expand=True)
        
        self.start_button = tk.Button(
            self.start_frame, 
            text="START PRANK", 
            command=self.go_fullscreen,
            font=("Arial", 14, "bold"),
            bg="red",
            fg="white",
            padx=20,
            pady=10
        )
        self.start_button.pack()
        
        tk.Label(self.start_frame, text="Note: Press ESC 10 times to exit", font=("Arial", 8)).pack(pady=10)

    def go_fullscreen(self):
        # ปรับหน้าต่างเป็น Fullscreen และเริ่มหน้าจอฟ้า
        self.start_frame.destroy()
        self.root.attributes('-fullscreen', True)
        self.root.configure(bg='#0078D7')
        self.root.config(cursor="none") # ซ่อนเมาส์
        
        # ผูกปุ่ม Esc สำหรับทางออกฉุกเฉิน
        self.root.bind('<Escape>', self.count_esc)
        
        self.setup_bsod_ui()
        self.update_progress()

    def setup_bsod_ui(self):
        # สร้าง Container หลักให้ชิดซ้ายเหมือน Windows ของจริง
        self.main_container = tk.Frame(self.root, bg='#0078D7')
        self.main_container.pack(fill='both', expand=True, padx=100, pady=80)

        # หน้าเศร้า :(
        tk.Label(self.main_container, text=":(", fg="white", bg="#0078D7", 
                 font=("Segoe UI", 120), anchor="w").pack(fill="x")

        # ข้อความแจ้งเตือน
        error_msg = ("Your PC ran into a problem and needs to restart. We're\n"
                     "just collecting some error info, and then we'll restart for\n"
                     "you.")
        tk.Label(self.main_container, text=error_msg, fg="white", bg="#0078D7", 
                 font=("Segoe UI", 25), justify="left", anchor="w").pack(fill="x", pady=20)

        # ตัวเลข %
        self.percent_label = tk.Label(self.main_container, text="0% complete", 
                                      fg="white", bg="#0078D7", font=("Segoe UI", 25), anchor="w")
        self.percent_label.pack(fill="x", pady=10)

        # ส่วนท้ายที่มี QR Code
        footer = tk.Frame(self.main_container, bg='#0078D7')
        footer.pack(fill="x", pady=40)

        # --- ส่วนสร้าง QR Code ของจริง ---
        qr = qrcode.QRCode(box_size=4, border=2)
        qr.add_data(self.meme_link)
        qr.make(fit=True)
        qr_img = qr.make_image(fill_color="black", back_color="white")
        
        # ปรับขนาดภาพให้พอดี (ประมาณ 120x120 pixels)
        qr_img = qr_img.resize((120, 120))
        
        # แปลงเป็น format ที่ Tkinter เข้าใจ
        self.qr_photo = ImageTk.PhotoImage(qr_img)
        
        # แสดงผล QR Code
        qr_label = tk.Label(footer, image=self.qr_photo, bg="white", bd=0)
        qr_label.pack(side='left', padx=(0, 20), anchor="n")
        # -------------------------------
        
        detail_text = ("For more information about this issue and possible fixes, visit https://www.windows.com/stopcode\n\n"
                       "If you call a support person, give them this info:\n"
                       "Stop code: CRITICAL_PROCESS_DIED")
        
        tk.Label(footer, text=detail_text, fg="white", bg="#0078D7", 
                 font=("Segoe UI", 12), justify="left", anchor="nw").pack(side='left')

    def update_progress(self):
        if self.percentage < 100:
            # สุ่มเพิ่มทีละ 1-5%
            self.percentage += random.randint(1, 5)
            if self.percentage > 100: self.percentage = 100
            
            self.percent_label.config(text=f"{self.percentage}% complete")
            
            # สุ่มหน่วงเวลา 0.5 - 2.5 วินาที เพื่อความเนียน
            self.root.after(random.randint(500, 2500), self.update_progress)

    def count_esc(self, event):
        self.esc_count += 1
        if self.esc_count >= 10:
            self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = BlueScreenPrank(root)
    root.mainloop()