import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading
import subprocess
import os
import sys
from pathlib import Path

def get_python_executable():
    if getattr(sys, 'frozen', False):
        return sys.executable
    else:
        return "python"

class AudioSeparator:
    def __init__(self, root):
        self.root = root
        self.root.title("AI 音频分离工具")
        self.root.geometry("700x600")

        self.processing = False
        self.current_process = None

        self.setup_ui()

    def setup_ui(self):
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        title_label = ttk.Label(main_frame, text="🎵  音频分离工具", font=("微软雅黑", 16, "bold"))
        title_label.pack(pady=(0, 5))

        credit_label = ttk.Label(main_frame, text="by 叫我空气作罢", font=("微软雅黑", 9))
        credit_label.pack(pady=(0, 15))

        input_frame = ttk.LabelFrame(main_frame, text="选择音频文件", padding="10")
        input_frame.pack(fill=tk.X, pady=5)

        self.file_path_var = tk.StringVar()
        ttk.Entry(input_frame, textvariable=self.file_path_var, width=60).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(input_frame, text="浏览", command=self.select_file).pack(side=tk.LEFT)

        options_frame = ttk.LabelFrame(main_frame, text="分离选项", padding="10")
        options_frame.pack(fill=tk.X, pady=5)

        ttk.Label(options_frame, text="分离模式:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.mode_var = tk.StringVar(value="2stems")
        mode_combo = ttk.Combobox(options_frame, textvariable=self.mode_var, state="readonly", width=20)
        mode_combo["values"] = ["2stems (人声/伴奏)", "4stems (人声/鼓/贝斯/其他)"]
        mode_combo.grid(row=0, column=1, sticky=tk.W)

        ttk.Label(options_frame, text="输出目录:").grid(row=1, column=0, sticky=tk.W, padx=(0, 5), pady=(10, 0))
        self.output_dir_var = tk.StringVar(value=str(Path.home() / "Music" / "音频分离结果"))
        ttk.Entry(options_frame, textvariable=self.output_dir_var, width=60).grid(row=1, column=1, sticky=tk.W, pady=(10, 0))

        quality_frame = ttk.LabelFrame(main_frame, text="质量设置", padding="10")
        quality_frame.pack(fill=tk.X, pady=5)

        self.quality_var = tk.StringVar(value="standard")
        ttk.Radiobutton(quality_frame, text="标准质量 (较快)", variable=self.quality_var,
                       value="standard").pack(anchor=tk.W)
        ttk.Radiobutton(quality_frame, text="高质量 (较慢)", variable=self.quality_var,
                       value="high").pack(anchor=tk.W, pady=(5, 0))

        self.start_btn = ttk.Button(main_frame, text="🚀 开始分离", command=self.start_separation)
        self.start_btn.pack(pady=15)

        progress_frame = ttk.LabelFrame(main_frame, text="处理进度", padding="10")
        progress_frame.pack(fill=tk.BOTH, expand=True, pady=5)

        self.progress_var = tk.StringVar(value="等待开始...")
        ttk.Label(progress_frame, textvariable=self.progress_var).pack(anchor=tk.W)

        self.progress_bar = ttk.Progressbar(progress_frame, mode="indeterminate")
        self.progress_bar.pack(fill=tk.X, pady=(10, 0))

        self.log_text = tk.Text(progress_frame, height=10, state="disabled")
        self.log_text.pack(fill=tk.BOTH, expand=True, pady=(10, 0))

        self.open_folder_btn = ttk.Button(main_frame, text="📂 打开输出目录",
                                          command=self.open_output_folder, state="disabled")
        self.open_folder_btn.pack(pady=10)

    def log(self, message):
        self.log_text.config(state="normal")
        self.log_text.insert(tk.END, message + "\n")
        self.log_text.see(tk.END)
        self.log_text.config(state="disabled")
        self.root.update()

    def select_file(self):
        file_path = filedialog.askopenfilename(
            title="选择音频文件",
            filetypes=[("音频文件", "*.mp3 *.wav *.flac *.m4a"), ("所有文件", "*.*")]
        )
        if file_path:
            self.file_path_var.set(file_path)

    def open_output_folder(self):
        output_dir = Path(self.output_dir_var.get())
        if output_dir.exists():
            os.startfile(str(output_dir))

    def start_separation(self):
        if self.processing:
            return

        file_path = self.file_path_var.get()
        if not file_path:
            messagebox.showwarning("警告", "请先选择音频文件！")
            return

        if not Path(file_path).exists():
            messagebox.showerror("错误", "文件不存在！")
            return

        self.processing = True
        self.start_btn.config(state="disabled")
        self.open_folder_btn.config(state="disabled")

        thread = threading.Thread(target=self.run_separation, args=(file_path,))
        thread.start()

    def run_separation(self, file_path):
        try:
            output_dir = Path(self.output_dir_var.get())
            output_dir.mkdir(parents=True, exist_ok=True)

            mode = self.mode_var.get()
            quality = self.quality_var.get()

            self.log(f"开始处理: {file_path}")
            self.progress_var.set("正在加载模型...")
            self.progress_bar.start()

            py_exec = get_python_executable()
            cmd = [py_exec, "-m", "demucs"]

            if "2stems" in mode:
                cmd.extend(["--two-stems", "vocals"])
            else:
                pass

            if quality == "standard":
                cmd.extend(["-n", "htdemucs"])
            else:
                cmd.extend(["-n", "htdemucs_ft"])

            cmd.extend(["--out", str(output_dir)])
            cmd.append(file_path)

            self.log(f"执行命令: {' '.join(cmd)}")
            self.progress_var.set("正在分离音频...")

            env = os.environ.copy()
            env['PYTHONIOENCODING'] = 'utf-8'
            env['PYTHONUTF8'] = '1'

            self.current_process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                encoding='utf-8',
                errors='replace',
                env=env,
                shell=False
            )

            for line in self.current_process.stdout:
                line = line.strip()
                if line:
                    self.log(line)

            self.current_process.wait()

            if self.current_process.returncode == 0:
                self.log("✅ 分离完成！")
                self.progress_var.set("分离完成！")
                messagebox.showinfo("成功", "音频分离完成！")
                self.open_folder_btn.config(state="normal")
            else:
                self.log("❌ 分离失败")
                self.progress_var.set("分离失败")
                messagebox.showerror("错误", "音频分离失败，请查看日志！")

        except Exception as e:
            self.log(f"❌ 错误: {str(e)}")
            self.progress_var.set("发生错误")
            messagebox.showerror("错误", f"发生错误: {str(e)}")

        finally:
            self.progress_bar.stop()
            self.processing = False
            self.start_btn.config(state="normal")
            self.current_process = None

if __name__ == "__main__":
    root = tk.Tk()
    app = AudioSeparator(root)
    root.mainloop()
