import json
import os
from datetime import datetime
import atexit

class AutoSaveManager:
    def __init__(self):
        self.backup_dir = "task_backups"
        self.status_file = "task_status.json"
        self.setup_directories()
        print("✅ Đã khởi động Auto Save Manager")
    
    def setup_directories(self):
        """Tạo thư mục backup nếu chưa tồn tại"""
        if not os.path.exists(self.backup_dir):
            os.makedirs(self.backup_dir)
    
    def save_all_tasks_on_shutdown(self):
        """Lưu tất cả tasks khi tắt server"""
        try:
            print("💾 Đang lưu tasks trước khi tắt...")
            
            # Lưu tasks từ dis1
            try:
                from dis1 import tasks as dis1_tasks
                if dis1_tasks:
                    self.save_dis1_tasks_manual(dis1_tasks)
                    print(f"✅ Đã lưu {len(dis1_tasks)} tasks từ dis1")
            except Exception as e:
                print(f"❌ Lỗi lưu dis1 tasks: {e}")
            
            # Lưu tasks từ dis2
            try:
                from dis2 import dis2_tasks
                if dis2_tasks:
                    self.save_dis2_tasks_manual(dis2_tasks)
                    print(f"✅ Đã lưu {len(dis2_tasks)} tasks từ dis2")
            except Exception as e:
                print(f"❌ Lỗi lưu dis2 tasks: {e}")
            
            # Lưu tasks từ dis3
            try:
                from dis3 import dis3_tasks
                if dis3_tasks:
                    self.save_dis3_tasks_manual(dis3_tasks)
                    print(f"✅ Đã lưu {len(dis3_tasks)} tasks từ dis3")
            except Exception as e:
                print(f"❌ Lỗi lưu dis3 tasks: {e}")
            
            # Lưu tasks từ dis4
            try:
                from dis4 import tasks as dis4_tasks
                if dis4_tasks:
                    self.save_dis4_tasks_manual(dis4_tasks)
                    print(f"✅ Đã lưu {len(dis4_tasks)} tasks từ dis4")
            except Exception as e:
                print(f"❌ Lỗi lưu dis4 tasks: {e}")
            
            # Lưu tasks từ dis5
            try:
                # Thử import với tên khác nhau
                try:
                    from dis5 import SPAM_TASKS, HANG_TASKS
                    spam_tasks = SPAM_TASKS
                    hang_tasks = HANG_TASKS
                except ImportError:
                    try:
                        from dis5 import spam_tasks, hang_tasks
                    except ImportError:
                        spam_tasks = {}
                        hang_tasks = {}
                
                if spam_tasks or hang_tasks:
                    self.save_dis5_tasks(spam_tasks, hang_tasks)
                    print(f"✅ Đã lưu {len(spam_tasks) + len(hang_tasks)} tasks từ dis5")
            except Exception as e:
                print(f"❌ Lỗi lưu dis5 tasks: {e}")
            
            # Lưu trạng thái tasks
            self.save_task_status()
            
            print("💾 Hoàn thành lưu tasks!")
            
        except Exception as e:
            print(f"❌ Lỗi khi lưu tasks: {e}")

    # CÁC HÀM MANUAL SAVE GIỮ NGUYÊN
    def save_dis1_tasks_manual(self, tasks):
        """Tự lưu tasks dis1"""
        try:
            tasks_to_save = {}
            for task_id, task in tasks.items():
                tasks_to_save[task_id] = {
                    'id': task.get('id'),
                    'token': task.get('token'),
                    'channel_id': task.get('channel_id'),
                    'file_content': task.get('file_content'),
                    'filename': task.get('filename'),
                    'delay': task.get('delay'),
                    'typing_duration': task.get('typing_duration'),
                    'running': task.get('running', False),
                    'is_typing': task.get('is_typing', False),
                    'sent_count': task.get('sent_count', 0),
                    'start_time': task.get('start_time'),
                    'last_log': task.get('last_log'),
                    'logs': task.get('logs', [])[-10:]
                }
            
            with open('dis1_tasks.json', 'w', encoding='utf-8') as f:
                json.dump(tasks_to_save, f, ensure_ascii=False, indent=2)
            print("✅ Đã lưu dis1 tasks")
        except Exception as e:
            print(f"❌ Lỗi lưu dis1: {e}")

    def save_dis2_tasks_manual(self, tasks):
        """Tự lưu tasks dis2"""
        try:
            tasks_to_save = {}
            for task_id, task in tasks.items():
                tasks_to_save[task_id] = {
                    'token': task.get('token'),
                    'channel_id': task.get('channel_id'),
                    'user_ids': task.get('user_ids'),
                    'delay': task.get('delay'),
                    'fake_typing': task.get('fake_typing'),
                    'messages_count': task.get('messages_count'),
                    'users_count': task.get('users_count'),
                    'status': task.get('status'),
                    'message_count': task.get('message_count')
                }
            
            with open('dis2_tasks.json', 'w', encoding='utf-8') as f:
                json.dump(tasks_to_save, f, ensure_ascii=False, indent=2)
            print("✅ Đã lưu dis2 tasks")
        except Exception as e:
            print(f"❌ Lỗi lưu dis2: {e}")

    def save_dis3_tasks_manual(self, tasks):
        """Tự lưu tasks dis3"""
        try:
            tasks_to_save = {}
            for task_id, task in tasks.items():
                tasks_to_save[task_id] = {
                    'token': task.get('token'),
                    'channel_id': task.get('channel_id'),
                    'delay': task.get('delay'),
                    'questions_count': task.get('questions_count'),
                    'answers_count': task.get('answers_count'),
                    'status': task.get('status'),
                    'poll_count': task.get('poll_count'),
                    'created_at': task.get('created_at')
                }
            
            with open('dis3_tasks.json', 'w', encoding='utf-8') as f:
                json.dump(tasks_to_save, f, ensure_ascii=False, indent=2)
            print("✅ Đã lưu dis3 tasks")
        except Exception as e:
            print(f"❌ Lỗi lưu dis3: {e}")

    def save_dis4_tasks_manual(self, tasks):
        """Tự lưu tasks dis4"""
        try:
            tasks_to_save = {}
            for task_id, task in tasks.items():
                tasks_to_save[task_id] = {
                    'token': task.get('token'),
                    'channel_id': task.get('channel_id'),
                    'message_id': task.get('message_id'),
                    'delay': task.get('delay'),
                    'typing_duration': task.get('typing_duration'),
                    'running': task.get('running', False),
                    'is_typing': task.get('is_typing', False),
                    'sent_count': task.get('sent_count', 0),
                    'total_lines': task.get('total_lines'),
                    'error': task.get('error'),
                    'last_action': task.get('last_action'),
                    'created_at': task.get('created_at')
                }
            
            with open('dis4_tasks.json', 'w', encoding='utf-8') as f:
                json.dump(tasks_to_save, f, ensure_ascii=False, indent=2)
            print("✅ Đã lưu dis4 tasks")
        except Exception as e:
            print(f"❌ Lỗi lưu dis4: {e}")
    
    def save_dis5_tasks(self, spam_tasks, hang_tasks):
        """Lưu tasks từ dis5 (voice)"""
        try:
            tasks_to_save = {
                'spam_tasks': {},
                'hang_tasks': {},
                'saved_at': datetime.now().isoformat()
            }
            
            # Lưu spam tasks
            for task_id, task in spam_tasks.items():
                tasks_to_save['spam_tasks'][task_id] = {
                    'token': getattr(task, 'token', ''),
                    'channel_id': getattr(task, 'channel_id', ''),
                    'mp3_file': getattr(task, 'mp3_file', ''),
                    'is_running': getattr(task, 'is_running', False),
                    'status': getattr(task, 'status', 'stopped'),
                    'start_time': getattr(task, 'start_time', datetime.now()).isoformat() if hasattr(task, 'start_time') else datetime.now().isoformat(),
                    'status_before_restart': getattr(task, 'is_running', False)
                }
            
            # Lưu hang tasks
            for task_id, task in hang_tasks.items():
                tasks_to_save['hang_tasks'][task_id] = {
                    'token': getattr(task, 'token', ''),
                    'channel_id': getattr(task, 'channel_id', ''),
                    'mute': getattr(task, 'mute', False),
                    'deaf': getattr(task, 'deaf', False),
                    'stream': getattr(task, 'stream', False),
                    'is_running': getattr(task, 'is_running', False),
                    'status': getattr(task, 'status', 'stopped'),
                    'start_time': getattr(task, 'start_time', datetime.now()).isoformat() if hasattr(task, 'start_time') else datetime.now().isoformat(),
                    'status_before_restart': getattr(task, 'is_running', False)
                }
            
            with open('dis5_tasks.json', 'w', encoding='utf-8') as f:
                json.dump(tasks_to_save, f, indent=2, ensure_ascii=False)
            print("✅ Đã lưu dis5 tasks")
                
        except Exception as e:
            print(f"❌ Lỗi lưu dis5 tasks: {e}")
    
    def save_task_status(self):
        """Lưu trạng thái thực tế của từng task"""
        try:
            task_status = {
                'dis1': {},
                'dis2': {},
                'dis3': {},
                'dis4': {},
                'dis5_spam': {},
                'dis5_hang': {},
                'last_saved': datetime.now().isoformat()
            }
            
            # Lưu trạng thái dis1
            try:
                from dis1 import tasks as dis1_tasks
                for task_id, task in dis1_tasks.items():
                    task_status['dis1'][str(task_id)] = {
                        'running': task.get('running', False),
                        'is_typing': task.get('is_typing', False),
                        'sent_count': task.get('sent_count', 0),
                        'last_log': task.get('last_log', ''),
                        'status_before_restart': task.get('running', False)
                    }
            except Exception as e:
                print(f"❌ Lỗi lưu status dis1: {e}")
            
            # Lưu trạng thái dis2
            try:
                from dis2 import dis2_tasks
                for task_id, task in dis2_tasks.items():
                    task_status['dis2'][str(task_id)] = {
                        'running': task.get('status') == 'running',
                        'sent_count': task.get('message_count', 0),
                        'status_before_restart': task.get('status') == 'running'
                    }
            except Exception as e:
                print(f"❌ Lỗi lưu status dis2: {e}")
            
            # Lưu trạng thái dis3
            try:
                from dis3 import dis3_tasks
                for task_id, task in dis3_tasks.items():
                    task_status['dis3'][str(task_id)] = {
                        'running': task.get('status') == 'running',
                        'poll_count': task.get('poll_count', 0),
                        'status_before_restart': task.get('status') == 'running'
                    }
            except Exception as e:
                print(f"❌ Lỗi lưu status dis3: {e}")
            
            # Lưu trạng thái dis4
            try:
                from dis4 import tasks as dis4_tasks
                for task_id, task in dis4_tasks.items():
                    task_status['dis4'][str(task_id)] = {
                        'running': task.get('running', False),
                        'sent_count': task.get('sent_count', 0),
                        'last_action': task.get('last_action', ''),
                        'status_before_restart': task.get('running', False)
                    }
            except Exception as e:
                print(f"❌ Lỗi lưu status dis4: {e}")
            
            # Lưu trạng thái dis5
            try:
                # Thử import với tên khác nhau
                try:
                    from dis5 import SPAM_TASKS, HANG_TASKS
                    spam_tasks = SPAM_TASKS
                    hang_tasks = HANG_TASKS
                except ImportError:
                    try:
                        from dis5 import spam_tasks, hang_tasks
                    except ImportError:
                        spam_tasks = {}
                        hang_tasks = {}
                
                for task_id, task in spam_tasks.items():
                    task_status['dis5_spam'][str(task_id)] = {
                        'running': getattr(task, 'is_running', False),
                        'status': getattr(task, 'status', 'stopped'),
                        'status_before_restart': getattr(task, 'is_running', False)
                    }
                
                for task_id, task in hang_tasks.items():
                    task_status['dis5_hang'][str(task_id)] = {
                        'running': getattr(task, 'is_running', False),
                        'status': getattr(task, 'status', 'stopped'),
                        'status_before_restart': getattr(task, 'is_running', False)
                    }
            except Exception as e:
                print(f"❌ Lỗi lưu status dis5: {e}")
            
            # Lưu file status
            with open(self.status_file, 'w', encoding='utf-8') as f:
                json.dump(task_status, f, indent=2, ensure_ascii=False)
                
            print(f"📊 Đã lưu trạng thái {sum(len(v) for v in task_status.values() if isinstance(v, dict))} tasks")
            
        except Exception as e:
            print(f"❌ Lỗi lưu task status: {e}")

    def load_all_tasks(self):
        """Tải tất cả tasks khi khởi động"""
        try:
            print("🔄 Đang tải tasks từ file...")
            
            # Tải tasks dis1
            try:
                from dis1 import load_tasks as load_dis1_tasks
                load_dis1_tasks()
                print("✅ Đã tải dis1 tasks")
            except Exception as e:
                print(f"❌ Lỗi tải dis1 tasks: {e}")
            
            # Tải tasks dis2
            try:
                from dis2 import load_tasks as load_dis2_tasks
                load_dis2_tasks()
                print("✅ Đã tải dis2 tasks")
            except Exception as e:
                print(f"❌ Lỗi tải dis2 tasks: {e}")
            
            # Tải tasks dis3
            try:
                from dis3 import load_tasks_from_file as load_dis3_tasks
                load_dis3_tasks()
                print("✅ Đã tải dis3 tasks")
            except Exception as e:
                print(f"❌ Lỗi tải dis3 tasks: {e}")
            
            # Tải tasks dis4
            try:
                from dis4 import load_tasks_from_file as load_dis4_tasks
                load_dis4_tasks()
                print("✅ Đã tải dis4 tasks")
            except Exception as e:
                print(f"❌ Lỗi tải dis4 tasks: {e}")
            
            # Tải tasks dis5
            try:
                self.load_dis5_tasks()
                print("✅ Đã tải dis5 tasks")
            except Exception as e:
                print(f"❌ Lỗi tải dis5 tasks: {e}")
            
            print("✅ Hoàn thành tải tasks!")
            
        except Exception as e:
            print(f"❌ Lỗi tổng khi tải tasks: {e}")

    def load_dis5_tasks(self):
        """Tải tasks từ dis5 (voice)"""
        try:
            if not os.path.exists('dis5_tasks.json'):
                print("⚠️ Không tìm thấy file dis5_tasks.json")
                return
            
            with open('dis5_tasks.json', 'r', encoding='utf-8') as f:
                saved_tasks = json.load(f)
            
            # Thử import với tên khác nhau
            try:
                from dis5 import SPAM_TASKS, HANG_TASKS
                spam_tasks = SPAM_TASKS
                hang_tasks = HANG_TASKS
            except ImportError:
                try:
                    from dis5 import spam_tasks, hang_tasks
                except ImportError:
                    spam_tasks = {}
                    hang_tasks = {}
            
            # Xóa tasks cũ
            spam_tasks.clear()
            hang_tasks.clear()
            
            # Tải spam tasks
            for task_id, task_data in saved_tasks.get('spam_tasks', {}).items():
                try:
                    from dis5 import SpamVoice
                    spam_task = SpamVoice(
                        task_id, 
                        task_data['token'], 
                        task_data['channel_id'], 
                        task_data['mp3_file']
                    )
                    spam_task.is_running = False
                    spam_task.status = "🔴 Đã dừng"
                    
                    spam_tasks[task_id] = spam_task
                    
                except Exception as e:
                    print(f"❌ Lỗi khôi phục spam task {task_id}: {e}")
            
            # Tải hang tasks
            for task_id, task_data in saved_tasks.get('hang_tasks', {}).items():
                try:
                    from dis5 import HangVoice
                    hang_task = HangVoice(
                        task_id,
                        task_data['token'],
                        task_data['channel_id'],
                        task_data['mute'],
                        task_data['deaf'],
                        task_data['stream']
                    )
                    hang_task.is_running = False
                    hang_task.status = "🔴 Đã dừng"
                    
                    hang_tasks[task_id] = hang_task
                    
                except Exception as e:
                    print(f"❌ Lỗi khôi phục hang task {task_id}: {e}")
                    
        except Exception as e:
            print(f"❌ Lỗi tải dis5 tasks: {e}")

# Tạo instance toàn cục
auto_save_manager = AutoSaveManager()

def cleanup():
    """Dọn dẹp khi thoát - LƯU TASKS KHI TẮT SERVER"""
    auto_save_manager.save_all_tasks_on_shutdown()

# Đăng ký cleanup khi thoát
atexit.register(cleanup)

# Hàm tiện ích để manual save
def manual_save_all():
    """Lưu tất cả tasks thủ công"""
    auto_save_manager.save_all_tasks_on_shutdown()

def get_task_statistics():
    """Lấy thống kê tasks"""
    stats = {}
    
    try:
        from dis1 import tasks as dis1_tasks
        stats['dis1'] = len(dis1_tasks)
    except:
        stats['dis1'] = 0
    
    try:
        from dis2 import dis2_tasks
        stats['dis2'] = len(dis2_tasks)
    except:
        stats['dis2'] = 0
    
    try:
        from dis3 import dis3_tasks
        stats['dis3'] = len(dis3_tasks)
    except:
        stats['dis3'] = 0
    
    try:
        from dis4 import tasks as dis4_tasks
        stats['dis4'] = len(dis4_tasks)
    except:
        stats['dis4'] = 0
    
    try:
        # Thử import với tên khác nhau
        try:
            from dis5 import SPAM_TASKS, HANG_TASKS
            spam_tasks = SPAM_TASKS
            hang_tasks = HANG_TASKS
        except ImportError:
            try:
                from dis5 import spam_tasks, hang_tasks
            except ImportError:
                spam_tasks = {}
                hang_tasks = {}
        
        stats['dis5_spam'] = len(spam_tasks)
        stats['dis5_hang'] = len(hang_tasks)
    except:
        stats['dis5_spam'] = 0
        stats['dis5_hang'] = 0
    
    stats['total_tasks'] = sum(stats.values())
    
    return stats
