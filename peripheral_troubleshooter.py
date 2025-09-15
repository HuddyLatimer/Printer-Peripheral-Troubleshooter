import tkinter as tk
from tkinter import ttk, scrolledtext, filedialog, messagebox
from dataclasses import dataclass
from typing import List, Dict
import json
from datetime import datetime


@dataclass
class Device:
    name: str
    device_type: str
    status: str
    driver_status: str
    additional_info: Dict = None
    issues: List[str] = None
    recommendations: List[str] = None


class DeviceScanner:
    def __init__(self):
        self.devices = []
    
    def scan_devices(self):
        self.devices = []
        self.devices.extend(self._mock_printers())
        self.devices.extend(self._mock_monitors())
        self.devices.extend(self._mock_keyboards())
        self.devices.extend(self._mock_mice())
        
        for device in self.devices:
            self._analyze_device(device)
        
        return self.devices
    
    def _mock_printers(self):
        return [
            Device(
                name="HP LaserJet Pro M404n",
                device_type="Printer",
                status="Online",
                driver_status="Installed",
                additional_info={"ink_level": 85, "connection": "USB"}
            ),
            Device(
                name="Canon PIXMA TR4520",
                device_type="Printer", 
                status="Offline",
                driver_status="Missing",
                additional_info={"ink_level": 15, "connection": "WiFi"}
            ),
            Device(
                name="Epson EcoTank ET-2720",
                device_type="Printer",
                status="Online",
                driver_status="Installed",
                additional_info={"ink_level": 5, "connection": "USB"}
            )
        ]
    
    def _mock_monitors(self):
        return [
            Device(
                name="Dell UltraSharp U2720Q",
                device_type="Monitor",
                status="Online",
                driver_status="Installed",
                additional_info={"resolution": "3840x2160", "connection": "USB-C"}
            ),
            Device(
                name="ASUS VG248QE",
                device_type="Monitor",
                status="Online",
                driver_status="Generic Driver",
                additional_info={"resolution": "1920x1080", "connection": "HDMI"}
            )
        ]
    
    def _mock_keyboards(self):
        return [
            Device(
                name="Logitech MX Keys",
                device_type="Keyboard",
                status="Online",
                driver_status="Installed",
                additional_info={"connection": "Bluetooth", "battery": 78}
            ),
            Device(
                name="Microsoft Wired Keyboard 600",
                device_type="Keyboard",
                status="Offline",
                driver_status="Installed",
                additional_info={"connection": "USB", "battery": None}
            )
        ]
    
    def _mock_mice(self):
        return [
            Device(
                name="Logitech MX Master 3",
                device_type="Mouse",
                status="Online",
                driver_status="Installed",
                additional_info={"connection": "Bluetooth", "battery": 45}
            ),
            Device(
                name="Generic USB Mouse",
                device_type="Mouse",
                status="Online",
                driver_status="Generic Driver",
                additional_info={"connection": "USB", "battery": None}
            )
        ]
    
    def _analyze_device(self, device):
        device.issues = []
        device.recommendations = []
        
        if device.status == "Offline":
            device.issues.append("Device is offline")
            if device.additional_info.get("connection") == "USB":
                device.recommendations.append("Check USB cable connection")
                device.recommendations.append("Try a different USB port")
            elif device.additional_info.get("connection") in ["WiFi", "Bluetooth"]:
                device.recommendations.append("Check wireless connection")
                device.recommendations.append("Restart device and reconnect")
        
        if device.driver_status == "Missing":
            device.issues.append("Driver not installed")
            device.recommendations.append("Install latest driver from manufacturer website")
            device.recommendations.append("Use Windows Update to find drivers")
        
        if device.driver_status == "Generic Driver":
            device.issues.append("Using generic driver")
            device.recommendations.append("Install manufacturer-specific driver for better performance")
        
        if device.device_type == "Printer":
            ink_level = device.additional_info.get("ink_level", 100)
            if ink_level < 10:
                device.issues.append("Very low ink/toner level")
                device.recommendations.append("Replace ink/toner cartridge immediately")
            elif ink_level < 25:
                device.issues.append("Low ink/toner level")
                device.recommendations.append("Consider replacing ink/toner cartridge soon")
        
        if device.additional_info.get("battery") is not None:
            battery = device.additional_info["battery"]
            if battery < 15:
                device.issues.append("Very low battery")
                device.recommendations.append("Charge device immediately")
            elif battery < 30:
                device.issues.append("Low battery")
                device.recommendations.append("Consider charging device soon")


class PeripheralTroubleshooterGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Peripheral Troubleshooter")
        self.root.geometry("1000x700")
        self.root.resizable(True, True)
        
        self.scanner = DeviceScanner()
        self.devices = []
        
        self.create_widgets()
        self.scan_devices()
    
    def create_widgets(self):
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        title_label = ttk.Label(main_frame, text="Peripheral Troubleshooter", font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 10))
        
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=1, column=0, sticky=(tk.W, tk.N), padx=(0, 10))
        
        scan_button = ttk.Button(button_frame, text="Scan Devices", command=self.scan_devices)
        scan_button.pack(pady=(0, 5), fill=tk.X)
        
        export_button = ttk.Button(button_frame, text="Export Report", command=self.export_report)
        export_button.pack(pady=(0, 5), fill=tk.X)
        
        refresh_button = ttk.Button(button_frame, text="Refresh View", command=self.refresh_view)
        refresh_button.pack(fill=tk.X)
        
        self.device_frame = ttk.Frame(main_frame)
        self.device_frame.grid(row=1, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))
        self.device_frame.columnconfigure(0, weight=1)
        self.device_frame.rowconfigure(0, weight=1)
        
        canvas = tk.Canvas(self.device_frame)
        scrollbar = ttk.Scrollbar(self.device_frame, orient="vertical", command=canvas.yview)
        self.scrollable_frame = ttk.Frame(canvas)
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        self.device_frame.columnconfigure(0, weight=1)
        self.device_frame.rowconfigure(0, weight=1)
        
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        canvas.bind_all("<MouseWheel>", _on_mousewheel)
    
    def scan_devices(self):
        self.devices = self.scanner.scan_devices()
        self.display_devices()
    
    def display_devices(self):
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        
        device_types = ["Printer", "Monitor", "Keyboard", "Mouse"]
        
        for device_type in device_types:
            type_devices = [d for d in self.devices if d.device_type == device_type]
            if not type_devices:
                continue
            
            type_frame = ttk.LabelFrame(self.scrollable_frame, text=f"{device_type}s", padding="10")
            type_frame.pack(fill=tk.X, padx=5, pady=5)
            
            for device in type_devices:
                self.create_device_widget(type_frame, device)
    
    def create_device_widget(self, parent, device):
        device_frame = ttk.Frame(parent, relief=tk.RIDGE, borderwidth=1)
        device_frame.pack(fill=tk.X, pady=5)
        
        header_frame = ttk.Frame(device_frame)
        header_frame.pack(fill=tk.X, padx=10, pady=5)
        
        name_label = ttk.Label(header_frame, text=device.name, font=("Arial", 12, "bold"))
        name_label.pack(side=tk.LEFT)
        
        status_color = "green" if device.status == "Online" else "red"
        status_label = ttk.Label(header_frame, text=f"Status: {device.status}", foreground=status_color)
        status_label.pack(side=tk.RIGHT)
        
        info_frame = ttk.Frame(device_frame)
        info_frame.pack(fill=tk.X, padx=10, pady=5)
        
        driver_label = ttk.Label(info_frame, text=f"Driver: {device.driver_status}")
        driver_label.pack(anchor=tk.W)
        
        if device.additional_info:
            for key, value in device.additional_info.items():
                if value is not None:
                    if key == "ink_level":
                        color = "red" if value < 25 else "orange" if value < 50 else "green"
                        info_label = ttk.Label(info_frame, text=f"Ink Level: {value}%", foreground=color)
                    elif key == "battery":
                        color = "red" if value < 30 else "orange" if value < 60 else "green"
                        info_label = ttk.Label(info_frame, text=f"Battery: {value}%", foreground=color)
                    else:
                        info_label = ttk.Label(info_frame, text=f"{key.replace('_', ' ').title()}: {value}")
                    info_label.pack(anchor=tk.W)
        
        if device.issues:
            issues_frame = ttk.LabelFrame(device_frame, text="Issues Found", padding="5")
            issues_frame.pack(fill=tk.X, padx=10, pady=5)
            
            for issue in device.issues:
                issue_label = ttk.Label(issues_frame, text=f"• {issue}", foreground="red")
                issue_label.pack(anchor=tk.W)
        
        if device.recommendations:
            rec_frame = ttk.LabelFrame(device_frame, text="Recommended Actions", padding="5")
            rec_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
            
            for rec in device.recommendations:
                rec_label = ttk.Label(rec_frame, text=f"• {rec}", foreground="blue")
                rec_label.pack(anchor=tk.W)
    
    def refresh_view(self):
        self.display_devices()
    
    def export_report(self):
        if not self.devices:
            messagebox.showwarning("No Data", "No devices found. Please scan devices first.")
            return
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            title="Save Troubleshooting Report"
        )
        
        if file_path:
            try:
                self.generate_report(file_path)
                messagebox.showinfo("Success", f"Report exported successfully to {file_path}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to export report: {str(e)}")
    
    def generate_report(self, file_path):
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write("PERIPHERAL TROUBLESHOOTING REPORT\n")
            f.write("=" * 50 + "\n")
            f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            
            device_types = ["Printer", "Monitor", "Keyboard", "Mouse"]
            
            for device_type in device_types:
                type_devices = [d for d in self.devices if d.device_type == device_type]
                if not type_devices:
                    continue
                
                f.write(f"{device_type.upper()}S\n")
                f.write("-" * 20 + "\n")
                
                for device in type_devices:
                    f.write(f"\nDevice: {device.name}\n")
                    f.write(f"Status: {device.status}\n")
                    f.write(f"Driver Status: {device.driver_status}\n")
                    
                    if device.additional_info:
                        for key, value in device.additional_info.items():
                            if value is not None:
                                f.write(f"{key.replace('_', ' ').title()}: {value}")
                                if key in ["ink_level", "battery"]:
                                    f.write("%")
                                f.write("\n")
                    
                    if device.issues:
                        f.write("\nIssues Found:\n")
                        for issue in device.issues:
                            f.write(f"  • {issue}\n")
                    
                    if device.recommendations:
                        f.write("\nRecommended Actions:\n")
                        for rec in device.recommendations:
                            f.write(f"  • {rec}\n")
                    
                    f.write("\n" + "-" * 40 + "\n")
                
                f.write("\n")
            
            total_devices = len(self.devices)
            devices_with_issues = len([d for d in self.devices if d.issues])
            
            f.write("SUMMARY\n")
            f.write("=" * 20 + "\n")
            f.write(f"Total devices scanned: {total_devices}\n")
            f.write(f"Devices with issues: {devices_with_issues}\n")
            f.write(f"Devices functioning normally: {total_devices - devices_with_issues}\n")


def main():
    root = tk.Tk()
    app = PeripheralTroubleshooterGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
