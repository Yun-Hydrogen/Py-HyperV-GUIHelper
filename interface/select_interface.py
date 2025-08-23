from PyQt5.QtWidgets import QWidget
from interface.Ui_select_interface import Ui_select_interfance
import subprocess
import qfluentwidgets
import json
from PyQt5.QtWidgets import QTableWidgetItem


class select_interface(QWidget, Ui_select_interfance):
    def __init__(self, parent=None):
        super().__init__(parent=parent)
        self.setupUi(self)
        
        self.FlashButton.setIcon(qfluentwidgets.FluentIcon.SYNC)
        self.FlashButton.clicked.connect(self.refresh_vm_list)
        
        # 连接表格选择事件
        self.TableWidget.itemSelectionChanged.connect(self.on_table_selection_changed)

        # 设置表格的样式
        table = self.TableWidget
        table.setBorderVisible(True)
        table.setBorderRadius(8)
        table.setWordWrap(False)
        table.setRowCount(3)
        table.setColumnCount(5)
        table.setHorizontalHeaderLabels(['虚拟机名字', '状态', 'CPU使用率', '已分配内存(M)', '配置版本'])
        table.verticalHeader().hide()

    def refresh_vm_list(self):
        self.get_vm_list()#刷新虚拟机列表

    def get_vm_list(self):
        try:
            # 首先尝试直接执行Get-VM
            result = subprocess.run([
                "powershell", 
                "-Command", 
                "Get-VM | Select-Object Name, State, CPUUsage, MemoryAssigned, Version | ConvertTo-Json"
            ], 
            capture_output=True, 
            text=True, 
            encoding='utf-8')
            
            if result.returncode == 0:
                print(f"[INFO]Get-VM命令执行成功:\n{result.stdout}")
                # 处理返回的数据
                self.populate_vm_table(result.stdout)
            else:
                print(f"[WARNING]Get-VM命令执行失败:\n{result.stderr}")
                w = qfluentwidgets.MessageBox("发生了错误ヽ(*。>Д<)o゜",f"Get-VM命令执行失败，原因如下：\n{result.stderr}\n请检查您的Hyper-V功能是否已启用，以及您是否具有足够的权限。",self.window())
                w.yesButton.setText("尝试以sudo执行(需要Windows开启该功能)")
                w.cancelButton.setText("取消")
                if w.exec():
                    # 尝试使用sudo执行
                    self.get_vm_list_with_sudo()
                else:
                    # 取消操作
                    pass
         # 其它异常
        except Exception as e:
                print(f"[WARNING]Get-VM命令执行失败:\n{e}")
                w = qfluentwidgets.MessageBox("发生了错误ヽ(*。>Д<)o゜",f"Get-VM命令执行失败，原因如下：\n{e}\n请检查您的Hyper-V功能是否已启用，以及您是否具有足够的权限。",self.window())
                w.yesButton.setText("尝试以sudo执行(需要Windows开启该功能)")
                w.cancelButton.setText("取消")
                if w.exec():
                    # 尝试使用sudo执行
                    self.get_vm_list_with_sudo()
                else:
                    # 取消操作
                    pass
            
    def get_vm_list_with_sudo(self):
        try:
            # 使用Windows sudo功能执行Get-VM命令
            result = subprocess.run([
                "sudo", 
                "powershell", 
                "-Command", 
                "Get-VM | Select-Object Name, State, CPUUsage, MemoryAssigned, Version | ConvertTo-Json"
            ], 
            capture_output=True, 
            text=True, 
            encoding='utf-8')
            
            
            if result.returncode == 0:# sudo执行成功
                print(f"[INFO]使用sudo执行Get-VM命令成功:\n{result.stdout}")
                # 处理返回的数据
                self.populate_vm_table(result.stdout)
            else:
                print(f"[ERROR]使用sudo执行Get-VM命令失败:\n{result.stderr}")
                w = qfluentwidgets.MessageBox("发生了错误ヽ(*。>Д<)o゜",f"Sudo Get-VM命令执行失败,请检查:\n1. 您的Windows版本支持sudo功能\n2. Hyper-V功能已启用\n3. 您具有足够的权限\n错误详情:\n{result.stderr}",self.window())
                w.yesButton.setText("重试")
                w.cancelButton.setText("取消")
                if w.exec():
                    self.get_vm_list()
                else:
                    pass

        except Exception as e:
                print(f"[WARNING]使用sudo获取虚拟机列表失败:\n{e}")
                w = qfluentwidgets.MessageBox("发生了错误ヽ(*。>Д<)o゜",f"Sudo Get-VM命令执行失败，请检查:\n1. 您的Windows版本支持sudo功能\n2. Hyper-V功能已启用\n3. 您具有足够的权限\n错误详情:\n{e}",self.window())
                w.yesButton.setText("重试")
                w.cancelButton.setText("取消")
                if w.exec():
                    # 重试
                    self.get_vm_list()
                else:
                    # 取消操作
                    pass
                    
    def populate_vm_table(self, json_data):
        try:
            # 解析JSON数据
            vm_data = json.loads(json_data)
            
            # 确保vm_data始终是列表格式（即使只有一个VM）
            if isinstance(vm_data, dict):
                vm_data = [vm_data]
            
            # 定义状态映射
            state_map = {
                1: "其他",
                2: "正在运行",
                3: "已关闭",
                4: "正在关机",
                5: "正在启动",
                6: "正在重启",
                7: "正在保存",
                8: "正在恢复",
                9: "正在暂停",
                10: "已暂停",
                11: "正在迁移",
                12: "正在导出",
                13: "正在测量",
                14: "正在复制",
                15: "正在重启待机",
                16: "正在重置",
                17: "正在驱动",
                18: "部分驱动",
                19: "挂起应用",
                20: "正在合成",
                21: "正在报告",
                22: "未检测到",
                23: "休眠中断",
                24: "正在检测",
                25: "预启动",
                26: "正在启动待机",
                27: "正在启动Hibernated",
                28: "正在启动执行待机",
                29: "正在启动执行Hibernated",
                30: "压缩",
                31: "正在等待应用挂起",
                32: "正在启动安全",
                33: "内部状态",
                99: "无法识别"
            }
            
            # 创建表格数据列表
            vmInfos = []
            for vm in vm_data:
                # 处理状态显示
                state_value = vm.get("State", 0)
                state_text = state_map.get(state_value, f"未知状态({state_value})")
                
                # 处理内存显示（转换为MB）
                memory_assigned = vm.get("MemoryAssigned", 0)
                memory_mb = round(memory_assigned / 1024 / 1024, 2) if memory_assigned > 0 else 0
                
                # 添加到列表
                vmInfos.append([
                    vm.get("Name", ""),
                    state_text,
                    str(vm.get("CPUUsage", 0)),
                    str(memory_mb),
                    vm.get("Version", "")
                ])
            
            # 设置表格行数
            self.TableWidget.setRowCount(len(vmInfos))
            
            # 填充表格数据
            for i, vmInfo in enumerate(vmInfos):
                for j in range(5):
                    self.TableWidget.setItem(i, j, QTableWidgetItem(vmInfo[j]))
                
        except json.JSONDecodeError as e:
            print(f"[ERROR]解析JSON数据时出错: {e}")
            qfluentwidgets.MessageBox("数据解析错误", f"无法解析返回的VM数据: {e}", self.window()).exec()
        except Exception as e:
            print(f"[ERROR]填充表格时出错: {e}")
            qfluentwidgets.MessageBox("数据处理错误", f"处理VM数据时出错: {e}", self.window()).exec()
            
    def on_table_selection_changed(self):
        # 获取选中的项
        selected_items = self.TableWidget.selectedItems()
        if selected_items:
            # 获取选中行的第一列（虚拟机名字）
            row = selected_items[0].row()
            vm_name = self.TableWidget.item(row, 0).text()
            # 将虚拟机名字填入LineEdit
            self.LineEdit.setText(vm_name)
            print(f"[INFO]已选择虚拟机: {vm_name}")
        else:
            # 没有选中项时清空LineEdit
            self.LineEdit.clear()