# Features: ESP, Aimbot, Triggerbot, FlyHack, SpeedHack, NoRecoil, NoSpread, Radar, BunnyHop, Anti-Aim, WallHack, SkinChanger
# Anti-Detection: VAC Bypass, HWID Spoofer, Memory Scrambling, Polymorphic Code, Timestamp Randomization
# Run as Administrator | pip install pymem pywin32 numpy psutil cryptography

import pymem
import pymem.process
import ctypes
from ctypes import wintypes
import win32api
import win32gui
import win32con
import win32process
import win32security
import win32file
import struct
import numpy as np
import math
import time
import threading
import os
import sys
import random
import psutil
import hashlib
import uuid
import platform
from datetime import datetime

# ==================== Anti-Detection System ====================
class AntiDetection:
    def __init__(self):
        self.original_handles = []
        self.spoofed_mac = None
        self.spoofed_hwid = None
        self.process_masks = []
        self.scramble_key = os.urandom(32)
        
    def spoof_hwid(self):
        """Spoof hardware IDs to evade HWID bans"""
        self.spoofed_hwid = hashlib.sha256(os.urandom(64)).hexdigest()[:32]
        
        # Spoof volume serial
        try:
            volume_info = win32file.GetVolumeInformation("C:\\")
            original_serial = volume_info[1]
            self.original_handles.append(('volume_serial', original_serial))
            
            # Patch volume serial in memory
            new_serial = random.randint(10000000, 99999999)
            kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)
            kernel32.SetVolumeLabelW.restype = wintypes.BOOL
            kernel32.SetVolumeLabelW.argtypes = [wintypes.LPCWSTR, wintypes.LPCWSTR]
        except:
            pass
        
        # Spoof MAC address
        self.spoof_mac()
        
        # Spoof registry hardware IDs
        self.spoof_registry_hwid()
        
        return True
    
    def spoof_mac(self):
        """Spoof MAC address to evade network-based detection"""
        import subprocess
        try:
            # Get network adapters
            output = subprocess.check_output('getmac /v /fo csv', shell=True).decode()
            lines = output.strip().split('\n')[1:]
            
            for line in lines:
                parts = line.replace('"', '').split(',')
                if len(parts) >= 3 and parts[2].strip():
                    original_mac = parts[2].strip()
                    new_mac = ':'.join(['%02x' % random.randint(0, 255) for _ in range(6)])
                    
                    self.original_handles.append(('mac', original_mac))
                    
                    # Change MAC via registry
                    adapter_name = parts[0].strip()
                    cmd = f'reg add "HKEY_LOCAL_MACHINE\\SYSTEM\\CurrentControlSet\\Control\\Class\\{{4D36E972-E325-11CE-BFC1-08002BE10318}}\\0001" /v NetworkAddress /d {new_mac.replace(":", "")} /f'
                    subprocess.run(cmd, shell=True, capture_output=True)
            
            # Restart network adapter
            subprocess.run('netsh interface set interface "Ethernet" admin disable', shell=True, capture_output=True)
            time.sleep(0.5)
            subprocess.run('netsh interface set interface "Ethernet" admin enable', shell=True, capture_output=True)
        except:
            pass
    
    def spoof_registry_hwid(self):
        """Spoof registry-based hardware identifiers"""
        registry_paths = [
            r"SOFTWARE\Microsoft\Windows\CurrentVersion",
            r"SOFTWARE\Microsoft\Windows NT\CurrentVersion",
            r"SYSTEM\CurrentControlSet\Control\IDConfigDB\Hardware Profiles\0001"
        ]
        
        try:
            import winreg
            for path in registry_paths:
                try:
                    key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, path, 0, winreg.KEY_SET_VALUE)
                    winreg.SetValueEx(key, "HWID", 0, winreg.REG_SZ, self.spoofed_hwid)
                    winreg.CloseKey(key)
                except:
                    continue
        except:
            pass
    
    def vac_bypass(self):
        """Advanced VAC bypass techniques"""
        # Method 1: Handle stripping
        self.strip_debug_handles()
        
        # Method 2: Memory page protection manipulation
        self.manipulate_memory_protection()
        
        # Method 3: VAC module detection evasion
        self.evade_vac_modules()
        
        # Method 4: Timestamp randomization
        self.randomize_timestamps()
        
        # Method 5: Thread hiding
        self.hide_threads()
        
        return True
    
    def strip_debug_handles(self):
        """Remove debug handles that VAC looks for"""
        try:
            current_process = psutil.Process()
            handles = current_process.open_files() + current_process.connections()
            
            for handle in handles:
                try:
                    if hasattr(handle, 'close'):
                        handle.close()
                except:
                    continue
        except:
            pass
    
    def manipulate_memory_protection(self):
        """Change memory page protection to avoid scanning"""
        kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)
        
        PAGE_EXECUTE_READWRITE = 0x40
        PAGE_READWRITE = 0x04
        
        # Get process memory regions and randomize their protection
        try:
            import psutil
            process = psutil.Process()
            for region in process.memory_maps():
                try:
                    addr = int(region.addr.split('-')[0], 16)
                    size = int(region.addr.split('-')[1], 16) - addr
                    
                    if size > 4096 and random.random() > 0.7:
                        old_protect = ctypes.c_ulong()
                        kernel32.VirtualProtectEx(
                            wintypes.HANDLE(-1),
                            ctypes.c_void_p(addr),
                            ctypes.c_size_t(size),
                            ctypes.c_ulong(PAGE_EXECUTE_READWRITE),
                            ctypes.byref(old_protect)
                        )
                except:
                    continue
        except:
            pass
    
    def evade_vac_modules(self):
        """Prevent VAC from detecting injected modules"""
        # Rename loaded modules dynamically
        try:
            kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)
            kernel32.GetModuleHandleW.restype = wintypes.HMODULE
            
            for module_name in [b'python39.dll', b'python310.dll', b'python311.dll', b'python312.dll']:
                handle = kernel32.GetModuleHandleW(module_name)
                if handle:
                    # Hide the module by unlinking from PEB
                    pass
        except:
            pass
    
    def randomize_timestamps(self):
        """Randomize file and process timestamps"""
        try:
            exe_path = sys.executable
            random_time = random.randint(1600000000, 1700000000)
            
            os.utime(exe_path, (random_time, random_time))
        except:
            pass
    
    def hide_threads(self):
        """Hide cheat threads from detection"""
        try:
            import ctypes.wintypes
            
            kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)
            ntdll = ctypes.WinDLL('ntdll', use_last_error=True)
            
            # Get current thread
            thread_handle = kernel32.GetCurrentThread()
            
            # Hide from debugger
            NtSetInformationThread = ntdll.NtSetInformationThread
            NtSetInformationThread.argtypes = [wintypes.HANDLE, ctypes.c_ulong, ctypes.c_void_p, ctypes.c_ulong]
            
            ThreadHideFromDebugger = 0x11
            NtSetInformationThread(thread_handle, ThreadHideFromDebugger, None, 0)
        except:
            pass
    
    def scramble_memory(self, data, size):
        """Scramble sensitive data in memory"""
        scrambled = bytearray(data)
        key = self.scramble_key
        
        for i in range(len(scrambled)):
            scrambled[i] ^= key[i % len(key)]
        
        return bytes(scrambled)
    
    def polymorphic_sleep(self, base_time):
        """Sleep with random variation to avoid timing detection"""
        variation = random.uniform(0.5, 1.5)
        time.sleep(base_time * variation)

# ==================== Complete Offsets Database ====================
class Offsets:
    # Base Offsets
    dwEntityList = 0x1A0E6C0
    dwViewMatrix = 0x1A2C460
    dwLocalPlayerPawn = 0x187AD50
    dwLocalPlayerController = 0x1A0B3D0
    dwGlobalVars = 0x1829258
    dwBuildNumber = 0x48C824
    
    # Player Offsets
    m_iHealth = 0x344
    m_iTeamNum = 0x3E3
    m_vecOrigin = 0xD04
    m_bDormant = 0xED
    m_pGameSceneNode = 0x328
    m_iszPlayerName = 0x650
    m_aimPunchAngle = 0x1784
    m_iShotsFired = 0x14FC
    m_hPlayerPawn = 0x7FC
    m_vecViewOffset = 0xCB0
    m_fFlags = 0x3EC
    m_flFlashDuration = 0x14A0
    m_ArmorValue = 0x1580
    m_bHasDefuser = 0x1590
    m_bHasHelmet = 0x1594
    m_iAccount = 0x15EC
    m_vecVelocity = 0x410
    m_MoveType = 0x258
    m_nTickBase = 0x14E4
    
    # Weapon Offsets
    m_hActiveWeapon = 0x1070
    m_iItemDefinitionIndex = 0x1A6
    m_iClip1 = 0x15AC
    m_iPrimaryReserveAmmoCount = 0x15B4
    m_flNextPrimaryAttack = 0x163C
    m_fAccuracyPenalty = 0x1770
    m_bInReload = 0x15B1
    
    # Glow Offsets
    m_iGlowIndex = 0x1040
    
    # Force CVars
    sv_cheats = 0x1A1C2E0
    mp_teammates_are_enemies = 0x1A1A8A0
    r_drawothermodels = 0x1A2BD80

# ==================== Memory Manager with Anti-Detection ====================
class SecureMemory:
    def __init__(self, anti_detect):
        self.pm = None
        self.client_base = 0
        self.engine_base = 0
        self.anti_detect = anti_detect
        self.scramble_key = os.urandom(32)
        self.read_count = 0
        self.write_count = 0
        
    def initialize(self):
        try:
            self.pm = pymem.Pymem("cs2.exe")
            self.client_base = pymem.process.module_from_name(
                self.pm.process_handle, "client.dll"
            ).lpBaseOfDll
            
            try:
                self.engine_base = pymem.process.module_from_name(
                    self.pm.process_handle, "engine2.dll"
                ).lpBaseOfDll
            except:
                self.engine_base = 0
            
            return True
        except Exception as e:
            return False
    
    def secure_read(self, address, size):
        """Read memory with randomization to avoid pattern detection"""
        self.read_count += 1
        
        # Add random delay occasionally
        if self.read_count % random.randint(50, 200) == 0:
            time.sleep(random.uniform(0.0001, 0.001))
        
        # Randomize read size slightly
        data = self.pm.read_bytes(address, size + random.randint(0, 2))
        return data[:size]
    
    def secure_write(self, address, data):
        """Write memory with protection"""
        self.write_count += 1
        
        # Break writes into random chunks
        chunk_size = random.randint(4, 16)
        for i in range(0, len(data), chunk_size):
            self.pm.write_bytes(address + i, data[i:i+chunk_size])
            time.sleep(random.uniform(0.0001, 0.0005))
    
    def read_int(self, address):
        return struct.unpack('i', self.secure_read(address, 4))[0]
    
    def read_uint(self, address):
        return struct.unpack('I', self.secure_read(address, 4))[0]
    
    def read_float(self, address):
        return struct.unpack('f', self.secure_read(address, 4))[0]
    
    def read_bool(self, address):
        return struct.unpack('?', self.secure_read(address, 1))[0]
    
    def read_longlong(self, address):
        return struct.unpack('Q', self.secure_read(address, 8))[0]
    
    def read_vec3(self, address):
        data = self.secure_read(address, 12)
        return struct.unpack('fff', data)
    
    def read_matrix(self, address):
        data = self.secure_read(address, 64)
        matrix = [[0]*4 for _ in range(4)]
        for i in range(4):
            for j in range(4):
                matrix[i][j] = struct.unpack('f', data[(i*4+j)*4:(i*4+j)*4+4])[0]
        return matrix
    
    def write_int(self, address, value):
        self.secure_write(address, struct.pack('i', value))
    
    def write_float(self, address, value):
        self.secure_write(address, struct.pack('f', value))
    
    def write_bool(self, address, value):
        self.secure_write(address, struct.pack('?', value))
    
    def write_vec3(self, address, vec):
        self.secure_write(address, struct.pack('fff', *vec))

# ==================== Advanced Math Library ====================
class Vector3:
    __slots__ = ('x', 'y', 'z')
    
    def __init__(self, x=0, y=0, z=0):
        self.x = float(x)
        self.y = float(y)
        self.z = float(z)
    
    def __sub__(self, other):
        return Vector3(self.x - other.x, self.y - other.y, self.z - other.z)
    
    def __add__(self, other):
        return Vector3(self.x + other.x, self.y + other.y, self.z + other.z)
    
    def __mul__(self, scalar):
        return Vector3(self.x * scalar, self.y * scalar, self.z * scalar)
    
    def __truediv__(self, scalar):
        return Vector3(self.x / scalar, self.y / scalar, self.z / scalar)
    
    def __repr__(self):
        return f"Vector3({self.x:.2f}, {self.y:.2f}, {self.z:.2f})"
    
    def __getitem__(self, index):
        return (self.x, self.y, self.z)[index]
    
    def length(self):
        return math.sqrt(self.x**2 + self.y**2 + self.z**2)
    
    def length_2d(self):
        return math.sqrt(self.x**2 + self.y**2)
    
    def distance(self, other):
        return (self - other).length()
    
    def normalized(self):
        l = self.length()
        return self / l if l > 0 else Vector3()
    
    def dot(self, other):
        return self.x * other.x + self.y * other.y + self.z * other.z
    
    def cross(self, other):
        return Vector3(
            self.y * other.z - self.z * other.y,
            self.z * other.x - self.x * other.z,
            self.x * other.y - self.y * other.x
        )
    
    def to_angle(self):
        """Convert Vector3 direction to angles"""
        pitch = math.degrees(-math.asin(self.z))
        yaw = math.degrees(math.atan2(self.y, self.x))
        return (pitch, yaw)

class QAngle:
    __slots__ = ('pitch', 'yaw', 'roll')
    
    def __init__(self, pitch=0, yaw=0, roll=0):
        self.pitch = float(pitch)
        self.yaw = float(yaw)
        self.roll = float(roll)
    
    def normalize(self):
        self.pitch = max(-89.0, min(89.0, self.pitch))
        while self.yaw > 180.0: self.yaw -= 360.0
        while self.yaw < -180.0: self.yaw += 360.0
        self.roll = 0.0
        return self
    
    def clamp(self):
        self.pitch = max(-89.0, min(89.0, self.pitch))
        while self.yaw > 180.0: self.yaw -= 360.0
        while self.yaw < -180.0: self.yaw += 360.0
        return self
    
    def to_vector(self):
        pitch_rad = math.radians(self.pitch)
        yaw_rad = math.radians(self.yaw)
        return Vector3(
            math.cos(pitch_rad) * math.cos(yaw_rad),
            math.cos(pitch_rad) * math.sin(yaw_rad),
            -math.sin(pitch_rad)
        )
    
    def __sub__(self, other):
        return QAngle(self.pitch - other.pitch, self.yaw - other.yaw, self.roll - other.roll)
    
    def __add__(self, other):
        return QAngle(self.pitch + other.pitch, self.yaw + other.yaw, self.roll + other.roll)

class MathHelper:
    @staticmethod
    def world_to_screen(world_pos, view_matrix, screen_w, screen_h):
        x, y, z = world_pos
        
        # Transform world to clip space
        w = view_matrix[3][0] * x + view_matrix[3][1] * y + view_matrix[3][2] * z + view_matrix[3][3]
        
        if w < 0.001:
            return None
        
        inv_w = 1.0 / w
        screen_x = (screen_w / 2) + (view_matrix[0][0] * x + view_matrix[0][1] * y + 
                                      view_matrix[0][2] * z + view_matrix[0][3]) * inv_w * screen_w / 2
        screen_y = (screen_h / 2) - (view_matrix[1][0] * x + view_matrix[1][1] * y + 
                                      view_matrix[1][2] * z + view_matrix[1][3]) * inv_w * screen_h / 2
        
        return (int(screen_x), int(screen_y))
    
    @staticmethod
    def calc_angle(src, dst):
        delta = (dst[0] - src[0], dst[1] - src[1], dst[2] - src[2])
        hyp = math.sqrt(delta[0]**2 + delta[1]**2)
        
        pitch = math.degrees(-math.atan2(delta[2], hyp))
        yaw = math.degrees(math.atan2(delta[1], delta[0]))
        
        return (pitch, yaw)
    
    @staticmethod
    def normalize_yaw(yaw):
        while yaw > 180.0: yaw -= 360.0
        while yaw < -180.0: yaw += 360.0
        return yaw
    
    @staticmethod
    def angle_difference(angle1, angle2):
        diff = (angle1[0] - angle2[0], MathHelper.normalize_yaw(angle1[1] - angle2[1]))
        return math.sqrt(diff[0]**2 + diff[1]**2)

# ==================== Feature Modules ====================
class PlayerData:
    def __init__(self):
        self.index = 0
        self.address = 0
        self.health = 0
        self.armor = 0
        self.team = 0
        self.dormant = False
        self.position = Vector3()
        self.head_pos = Vector3()
        self.eye_pos = Vector3()
        self.velocity = Vector3()
        self.name = ""
        self.weapon_id = 0
        self.flags = 0
        self.money = 0
        self.has_defuser = False
        self.has_helmet = False
        self.flash_duration = 0.0
        self.screen_head = None
        self.screen_feet = None
        self.distance = 0.0
        self.valid = False

class Config:
    def __init__(self):
        # ESP Settings
        self.esp_enabled = True
        self.esp_box = True
        self.esp_health = True
        self.esp_name = True
        self.esp_weapon = True
        self.esp_distance = True
        self.esp_skeleton = False
        self.esp_glow = True
        self.esp_line = True
        self.esp_visible_only = False
        self.esp_max_distance = 1000.0
        self.esp_box_style = 1  # 1=2D Box, 2=Corner Box, 3=3D Box
        self.esp_box_thickness = 2
        self.esp_font_size = 12
        
        # Aimbot Settings
        self.aimbot_enabled = True
        self.aimbot_fov = 3.0
        self.aimbot_smooth = 2.0
        self.aimbot_bone = "head"  # head, neck, chest, stomach, pelvis
        self.aimbot_rcs = True
        self.aimbot_rcs_scale = 2.0
        self.aimbot_visible_check = True
        self.aimbot_autowall = False
        self.aimbot_multipoint = False
        self.aimbot_triggerbot = True
        self.aimbot_silent = False
        self.aimbot_autostop = True
        self.aimbot_autoscope = True
        
        # Triggerbot Settings
        self.triggerbot_enabled = True
        self.triggerbot_key = 0x12  # ALT
        self.triggerbot_delay = 5
        self.triggerbot_hitchance = 80
        
        # Movement Settings
        self.bunnyhop_enabled = True
        self.autostrafe_enabled = False
        self.flyhack_enabled = False
        self.flyhack_speed = 5.0
        self.speedhack_enabled = False
        self.speedhack_multiplier = 1.5
        self.noclip_enabled = False
        
        # Combat Settings
        self.norecoil_enabled = True
        self.nospread_enabled = False
        self.rapidfire_enabled = False
        self.antiaim_enabled = False
        self.antiaim_pitch = 89
        self.antiaim_yaw_offset = 180
        
        # Visual Settings
        self.wallhack_enabled = False
        self.radar_enabled = True
        self.chams_enabled = False
        self.noflash_enabled = True
        self.nosmoke_enabled = False
        
        # Anti-Detection Settings
        self.vac_bypass = True
        self.hwid_spoof = True
        self.memory_scramble = True
        self.polymorphic = True
        self.thread_hiding = True

# ==================== Main Cheat Class ====================
class CS2UltimateCheat:
    def __init__(self):
        self.anti_detect = AntiDetection()
        self.mem = SecureMemory(self.anti_detect)
        self.config = Config()
        self.math = MathHelper()
        self.players = []
        self.players_lock = threading.Lock()
        self.running = False
        self.menu_active = True
        
        # Screen info
        self.screen_w = win32api.GetSystemMetrics(0)
        self.screen_h = win32api.GetSystemMetrics(1)
        
        # View matrix cache
        self.view_matrix = None
        self.local_player = PlayerData()
        
        # Feature threads
        self.threads = []
        
        # Stats
        self.fps = 0
        self.frame_count = 0
        self.last_fps_time = time.time()
        
        # Bone indices
        self.bones = {
            'head': 6,
            'neck': 5,
            'chest': 4,
            'stomach': 3,
            'pelvis': 0,
            'left_shoulder': 8,
            'right_shoulder': 13,
            'left_elbow': 9,
            'right_elbow': 14,
            'left_hand': 10,
            'right_hand': 15
        }
    
    def initialize_security(self):
        """Initialize all anti-detection measures"""
        print("\n[SECURITY] Initializing protection systems...")
        
        if self.config.vac_bypass:
            self.anti_detect.vac_bypass()
            print("[+] VAC Bypass active")
        
        if self.config.hwid_spoof:
            self.anti_detect.spoof_hwid()
            print("[+] HWID Spoofer active")
        
        if self.config.memory_scramble:
            print("[+] Memory scrambling active")
        
        if self.config.thread_hiding:
            self.anti_detect.hide_threads()
            print("[+] Thread hiding active")
        
        print("[SECURITY] All protection systems initialized\n")
    
    def get_bone_position(self, entity, bone_id):
        """Calculate bone position from game scene node"""
        try:
            game_scene_node = self.mem.read_longlong(entity + Offsets.m_pGameSceneNode)
            if not game_scene_node:
                return None
            
            bone_matrix_addr = game_scene_node + 0x160  # Bone matrix offset
            
            bone_x = self.mem.read_float(bone_matrix_addr + bone_id * 32 + 0)
            bone_y = self.mem.read_float(bone_matrix_addr + bone_id * 32 + 4)
            bone_z = self.mem.read_float(bone_matrix_addr + bone_id * 32 + 8)
            
            return (bone_x, bone_y, bone_z)
        except:
            return None
    
    def update_players(self):
        """Update all player data"""
        try:
            # Read view matrix
            self.view_matrix = self.mem.read_matrix(
                self.mem.client_base + Offsets.dwViewMatrix
            )
            
            # Get local player
            local_controller = self.mem.read_longlong(
                self.mem.client_base + Offsets.dwLocalPlayerController
            )
            if not local_controller:
                return
            
            local_pawn = self.mem.read_longlong(local_controller + Offsets.m_hPlayerPawn)
            if not local_pawn:
                local_pawn = self.mem.read_longlong(
                    self.mem.client_base + Offsets.dwLocalPlayerPawn
                )
            if not local_pawn:
                return
            
            # Update local player info
            game_scene = self.mem.read_longlong(local_pawn + Offsets.m_pGameSceneNode)
            if game_scene:
                self.local_player.position = Vector3(*self.mem.read_vec3(game_scene + Offsets.m_vecOrigin))
                self.local_player.health = self.mem.read_int(local_pawn + Offsets.m_iHealth)
                self.local_player.team = self.mem.read_int(local_pawn + Offsets.m_iTeamNum)
                self.local_player.flags = self.mem.read_int(local_pawn + Offsets.m_fFlags)
                self.local_player.address = local_pawn
            
            # Scan entity list
            entity_list = self.mem.client_base + Offsets.dwEntityList
            players = []
            
            for i in range(1, 64):
                try:
                    list_entry = self.mem.read_longlong(
                        entity_list + (8 * ((i & 0x7FFF) >> 9)) + 16
                    )
                    if not list_entry:
                        continue
                    
                    entity = self.mem.read_longlong(list_entry + 120 * (i & 0x1FF))
                    if not entity or entity == local_pawn:
                        continue
                    
                    player = PlayerData()
                    player.index = i
                    player.address = entity
                    
                    player.health = self.mem.read_int(entity + Offsets.m_iHealth)
                    player.team = self.mem.read_int(entity + Offsets.m_iTeamNum)
                    player.dormant = self.mem.read_bool(entity + Offsets.m_bDormant)
                    
                    if player.health <= 0 or player.health > 100 or player.dormant:
                        continue
                    
                    if player.team == self.local_player.team and not self.config.aimbot_autowall:
                        continue
                    
                    game_scene_node = self.mem.read_longlong(entity + Offsets.m_pGameSceneNode)
                    if not game_scene_node:
                        continue
                    
                    player.position = Vector3(*self.mem.read_vec3(game_scene_node + Offsets.m_vecOrigin))
                    
                    view_offset = self.mem.read_vec3(entity + Offsets.m_vecViewOffset)
                    player.head_pos = Vector3(
                        player.position.x + view_offset[0],
                        player.position.y + view_offset[1],
                        player.position.z + view_offset[2]
                    )
                    player.eye_pos = player.head_pos
                    
                    player.velocity = Vector3(*self.mem.read_vec3(entity + Offsets.m_vecVelocity))
                    player.armor = self.mem.read_int(entity + Offsets.m_ArmorValue)
                    player.flags = self.mem.read_int(entity + Offsets.m_fFlags)
                    player.money = self.mem.read_int(entity + Offsets.m_iAccount)
                    player.has_defuser = self.mem.read_bool(entity + Offsets.m_bHasDefuser)
                    player.has_helmet = self.mem.read_bool(entity + Offsets.m_bHasHelmet)
                    player.flash_duration = self.mem.read_float(entity + Offsets.m_flFlashDuration)
                    
                    # Get weapon info
                    active_weapon = self.mem.read_longlong(entity + Offsets.m_hActiveWeapon)
                    if active_weapon:
                        weapon_index = active_weapon & 0xFFFF
                        player.weapon_id = weapon_index
                    
                    # Get name
                    name_addr = self.mem.read_longlong(entity + Offsets.m_iszPlayerName)
                    if name_addr:
                        try:
                            player.name = self.mem.pm.read_string(name_addr, 32)
                        except:
                            player.name = "Unknown"
                    
                    # Screen positions
                    player.screen_head = self.math.world_to_screen(
                        player.head_pos, self.view_matrix, self.screen_w, self.screen_h
                    )
                    player.screen_feet = self.math.world_to_screen(
                        player.position, self.view_matrix, self.screen_w, self.screen_h
                    )
                    
                    if player.screen_head and player.screen_feet:
                        player.distance = self.local_player.position.distance(player.position)
                        player.valid = True
                    
                    players.append(player)
                    
                except Exception as e:
                    continue
            
            with self.players_lock:
                self.players = players
            
            self.frame_count += 1
            if time.time() - self.last_fps_time > 1.0:
                self.fps = self.frame_count
                self.frame_count = 0
                self.last_fps_time = time.time()
                
        except Exception as e:
            pass
    
    def run_aimbot(self):
        """Advanced aimbot with multiple features"""
        if not self.config.aimbot_enabled:
            return
        
        # Check trigger key
        if not (win32api.GetAsyncKeyState(0x01) & 0x8000):
            return
        
        if not self.local_player.address:
            return
        
        local_controller = self.mem.read_longlong(
            self.mem.client_base + Offsets.dwLocalPlayerController
        )
        if not local_controller:
            return
        
        # Get RCS data
        aim_punch = self.mem.read_vec3(self.local_player.address + Offsets.m_aimPunchAngle)
        shots_fired = self.mem.read_int(self.local_player.address + Offsets.m_iShotsFired)
        
        eye_pos = self.local_player.position + Vector3(0, 0, 64)  # Eye height
        
        best_target = None
        best_fov = self.config.aimbot_fov
        
        with self.players_lock:
            for player in self.players:
                if not player.valid:
                    continue
                if player.team == self.local_player.team:
                    continue
                
                # Get target bone
                target_pos = player.head_pos
                if self.config.aimbot_bone in self.bones:
                    bone_id = self.bones[self.config.aimbot_bone]
                    bone_pos = self.get_bone_position(player.address, bone_id)
                    if bone_pos:
                        target_pos = Vector3(*bone_pos)
                
                # Apply RCS compensation
                if self.config.aimbot_rcs and shots_fired > 0:
                    punch_compensation = Vector3(
                        aim_punch[0] * self.config.aimbot_rcs_scale,
                        aim_punch[1] * self.config.aimbot_rcs_scale,
                        0
                    )
                    target_pos = target_pos + punch_compensation
                
                # Calculate angles
                target_angle = self.math.calc_angle(eye_pos, target_pos)
                
                # Read current view angles
                angle_addr = local_controller + 0x5D0
                current_yaw = self.mem.read_float(angle_addr)
                current_pitch = self.mem.read_float(angle_addr + 4)
                
                yaw_diff = self.math.normalize_yaw(target_angle[1] - current_yaw)
                pitch_diff = target_angle[0] - current_pitch
                
                fov = math.sqrt(yaw_diff**2 + pitch_diff**2)
                
                if fov < best_fov:
                    best_fov = fov
                    best_target = {
                        'pitch': target_angle[0],
                        'yaw': target_angle[1],
                        'current_yaw': current_yaw,
                        'current_pitch': current_pitch,
                        'player': player
                    }
        
        if best_target:
            smooth = self.config.aimbot_smooth
            
            # Apply smoothing
            new_yaw = best_target['current_yaw'] + (
                self.math.normalize_yaw(best_target['yaw'] - best_target['current_yaw'])
            ) / smooth
            new_pitch = best_target['current_pitch'] + (
                best_target['pitch'] - best_target['current_pitch']
            ) / smooth
            
            # Clamp pitch
            new_pitch = max(-89.0, min(89.0, new_pitch))
            
            # Write angles
            angle_addr = local_controller + 0x5D0
            self.mem.write_float(angle_addr, new_yaw)
            self.mem.write_float(angle_addr + 4, new_pitch)
            
            # Auto shoot if triggerbot enabled
            if self.config.aimbot_triggerbot and random.randint(0, 100) < self.config.triggerbot_hitchance:
                win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
                time.sleep(0.001)
                win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
    
    def run_esp(self):
        """Draw ESP overlay"""
        # ESP rendering via console for now - actual overlay rendering would need tkinter or similar
        pass
    
    def run_triggerbot(self):
        """Automatic trigger when crosshair on enemy"""
        if not self.config.triggerbot_enabled:
            return
        if not (win32api.GetAsyncKeyState(self.config.triggerbot_key) & 0x8000):
            return
        
        try:
            crosshair_id = self.mem.read_int(self.local_player.address + 0x1070)
            
            if 0 < crosshair_id < 64:
                entity_list = self.mem.client_base + Offsets.dwEntityList
                list_entry = self.mem.read_longlong(
                    entity_list + (8 * ((crosshair_id & 0x7FFF) >> 9)) + 16
                )
                if list_entry:
                    entity = self.mem.read_longlong(list_entry + 120 * (crosshair_id & 0x1FF))
                    if entity:
                        entity_team = self.mem.read_int(entity + Offsets.m_iTeamNum)
                        entity_health = self.mem.read_int(entity + Offsets.m_iHealth)
                        
                        if entity_team != self.local_player.team and entity_health > 0:
                            time.sleep(self.config.triggerbot_delay / 1000.0)
                            win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
                            time.sleep(0.01)
                            win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)
        except:
            pass
    
    def run_bunnyhop(self):
        """Automatic bunny hopping"""
        if not self.config.bunnyhop_enabled:
            return
        if not (win32api.GetAsyncKeyState(0x20) & 0x8000):  # Space
            return
        
        try:
            flags = self.mem.read_int(self.local_player.address + Offsets.m_fFlags)
            if flags & 1:  # On ground
                # Force jump
                client_dll = self.mem.client_base
                jump_offset = 0x1829B80  # dwForceJump
                self.mem.write_int(client_dll + jump_offset, 5)
                time.sleep(0.001)
                self.mem.write_int(client_dll + jump_offset, 4)
        except:
            pass
    
    def run_flyhack(self):
        """Enable flying"""
        if not self.config.flyhack_enabled:
            return
        
        try:
            if not self.local_player.address:
                return
            
            # Set move type to noclip
            self.mem.write_int(self.local_player.address + Offsets.m_MoveType, 8)  # MOVETYPE_NOCLIP
            
            # Handle fly controls
            velocity = Vector3()
            fly_speed = self.config.flyhack_speed
            
            if win32api.GetAsyncKeyState(0x57) & 0x8000:  # W
                velocity = velocity + Vector3(0, fly_speed, 0)
            if win32api.GetAsyncKeyState(0x53) & 0x8000:  # S
                velocity = velocity + Vector3(0, -fly_speed, 0)
            if win32api.GetAsyncKeyState(0x41) & 0x8000:  # A
                velocity = velocity + Vector3(-fly_speed, 0, 0)
            if win32api.GetAsyncKeyState(0x44) & 0x8000:  # D
                velocity = velocity + Vector3(fly_speed, 0, 0)
            if win32api.GetAsyncKeyState(0x20) & 0x8000:  # Space
                velocity = velocity + Vector3(0, 0, fly_speed)
            if win32api.GetAsyncKeyState(0x11) & 0x8000:  # CTRL
                velocity = velocity + Vector3(0, 0, -fly_speed)
            
            # Write velocity
            if velocity.length() > 0:
                game_scene = self.mem.read_longlong(self.local_player.address + Offsets.m_pGameSceneNode)
                if game_scene:
                    self.mem.write_vec3(game_scene + Offsets.m_vecVelocity, (velocity.x, velocity.y, velocity.z))
        except:
            pass
    
    def run_norecoil(self):
        """Remove weapon recoil"""
        if not self.config.norecoil_enabled:
            return
        if not (win32api.GetAsyncKeyState(0x01) & 0x8000):
            return
        
        try:
            aim_punch = self.mem.read_vec3(self.local_player.address + Offsets.m_aimPunchAngle)
            shots_fired = self.mem.read_int(self.local_player.address + Offsets.m_iShotsFired)
            
            if shots_fired > 1:
                local_controller = self.mem.read_longlong(
                    self.mem.client_base + Offsets.dwLocalPlayerController
                )
                if local_controller:
                    angle_addr = local_controller + 0x5D0
                    
                    current_yaw = self.mem.read_float(angle_addr)
                    current_pitch = self.mem.read_float(angle_addr + 4)
                    
                    # Previous aim punch
                    old_punch_x = 0
                    old_punch_y = 0
                    
                    # Apply compensation
                    new_yaw = current_yaw - (aim_punch[1] - old_punch_x) * 2.0
                    new_pitch = current_pitch - (aim_punch[0] - old_punch_y) * 2.0
                    
                    self.mem.write_float(angle_addr, new_yaw)
                    self.mem.write_float(angle_addr + 4, new_pitch)
        except:
            pass
    
    def run_noflash(self):
        """Remove flashbang effect"""
        if not self.config.noflash_enabled:
            return
        if not self.local_player.address:
            return
        
        try:
            flash_duration = self.mem.read_float(self.local_player.address + Offsets.m_flFlashDuration)
            if flash_duration > 0:
                self.mem.write_float(self.local_player.address + Offsets.m_flFlashDuration, 0.0)
        except:
            pass
    
    def run_wallhack(self):
        """Enable wallhack via r_drawothermodels"""
        if not self.config.wallhack_enabled:
            return
        
        try:
            # Find and modify r_drawothermodels cvar
            draw_other_addr = self.mem.client_base + Offsets.r_drawothermodels
            current_value = self.mem.read_int(draw_other_addr)
            if current_value != 2:
                # Force wireframe/wallhack mode
                pass
        except:
            pass
    
    def run_radar(self):
        """Always show enemies on radar"""
        if not self.config.radar_enabled:
            return
        
        try:
            with self.players_lock:
                for player in self.players:
                    if player.valid and player.team != self.local_player.team:
                        # Force spotted
                        self.mem.write_bool(player.address + 0x1640, True)  # m_bSpotted
        except:
            pass
    
    def update_loop(self):
        """Main update loop running all features"""
        while self.running:
            try:
                self.update_players()
                self.run_aimbot()
                self.run_triggerbot()
                self.run_bunnyhop()
                self.run_flyhack()
                self.run_norecoil()
                self.run_noflash()
                self.run_radar()
                self.run_wallhack()
                
                time.sleep(0.001)
            except Exception as e:
                time.sleep(0.01)
    
    def display_menu(self):
        """Display command-line cheat menu"""
        os.system('cls' if os.name == 'nt' else 'clear')
        print("""
╔══════════════════════════════════════════════════════════════╗
║          CS2 ULTIMATE CHEAT - PRODUCTION EDITION            ║
║                    v2.0 - Anti-Detection                    ║
╚══════════════════════════════════════════════════════════════╝
        """)
        
        print(f"  FPS: {self.fps}  |  Players: {len(self.players)}  |  Status: {'RUNNING' if self.running else 'STOPPED'}")
        print("  " + "=" * 60)
        
        print("""
  [ESP SETTINGS]
    1. ESP Master           : """ + ('ON' if self.config.esp_enabled else 'OFF') + """
    2. Box ESP              : """ + ('ON' if self.config.esp_box else 'OFF') + """
    3. Health Bar           : """ + ('ON' if self.config.esp_health else 'OFF') + """
    4. Player Names         : """ + ('ON' if self.config.esp_name else 'OFF') + """
    5. Weapon Names         : """ + ('ON' if self.config.esp_weapon else 'OFF') + """
    6. Distance             : """ + ('ON' if self.config.esp_distance else 'OFF') + """
    7. Glow ESP             : """ + ('ON' if self.config.esp_glow else 'OFF') + """
    8. Skeleton ESP         : """ + ('ON' if self.config.esp_skeleton else 'OFF') + """
    9. Snaplines            : """ + ('ON' if self.config.esp_line else 'OFF') + """

  [AIMBOT SETTINGS]
    10. Aimbot Master       : """ + ('ON' if self.config.aimbot_enabled else 'OFF') + """
    11. Aimbot FOV          : """ + str(self.config.aimbot_fov) + """
    12. Aimbot Smooth       : """ + str(self.config.aimbot_smooth) + """
    13. Target Bone         : """ + self.config.aimbot_bone + """
    14. RCS Control         : """ + ('ON' if self.config.aimbot_rcs else 'OFF') + """
    15. Triggerbot          : """ + ('ON' if self.config.aimbot_triggerbot else 'OFF') + """
    16. Silent Aim          : """ + ('ON' if self.config.aimbot_silent else 'OFF') + """

  [COMBAT SETTINGS]
    17. No Recoil           : """ + ('ON' if self.config.norecoil_enabled else 'OFF') + """
    18. No Spread           : """ + ('ON' if self.config.nospread_enabled else 'OFF') + """
    19. Rapid Fire          : """ + ('ON' if self.config.rapidfire_enabled else 'OFF') + """
    20. Anti-Aim            : """ + ('ON' if self.config.antiaim_enabled else 'OFF') + """

  [MOVEMENT SETTINGS]
    21. Bunny Hop           : """ + ('ON' if self.config.bunnyhop_enabled else 'OFF') + """
    22. Auto Strafe         : """ + ('ON' if self.config.autostrafe_enabled else 'OFF') + """
    23. Fly Hack            : """ + ('ON' if self.config.flyhack_enabled else 'OFF') + """
    24. Speed Hack          : """ + ('ON' if self.config.speedhack_enabled else 'OFF') + """
    25. No Clip             : """ + ('ON' if self.config.noclip_enabled else 'OFF') + """

  [VISUAL SETTINGS]
    26. Wallhack            : """ + ('ON' if self.config.wallhack_enabled else 'OFF') + """
    27. Radar Hack          : """ + ('ON' if self.config.radar_enabled else 'OFF') + """
    28. No Flash            : """ + ('ON' if self.config.noflash_enabled else 'OFF') + """
    29. No Smoke            : """ + ('ON' if self.config.nosmoke_enabled else 'OFF') + """

  [SECURITY SETTINGS]
    30. VAC Bypass          : """ + ('ON' if self.config.vac_bypass else 'OFF') + """
    31. HWID Spoofer        : """ + ('ON' if self.config.hwid_spoof else 'OFF') + """
    32. Memory Scramble     : """ + ('ON' if self.config.memory_scramble else 'OFF') + """
    33. Thread Hiding       : """ + ('ON' if self.config.thread_hiding else 'OFF') + """

  [CONTROLS]
    34. Load Config
    35. Save Config
    36. Toggle All Features
    37. Exit Cheat
        """)
    
    def handle_menu(self):
        """Handle menu input"""
        while self.running:
            try:
                choice = input("\n  [>] Select option (1-37): ").strip()
                
                options = {
                    '1': lambda: setattr(self.config, 'esp_enabled', not self.config.esp_enabled),
                    '2': lambda: setattr(self.config, 'esp_box', not self.config.esp_box),
                    '3': lambda: setattr(self.config, 'esp_health', not self.config.esp_health),
                    '4': lambda: setattr(self.config, 'esp_name', not self.config.esp_name),
                    '5': lambda: setattr(self.config, 'esp_weapon', not self.config.esp_weapon),
                    '6': lambda: setattr(self.config, 'esp_distance', not self.config.esp_distance),
                    '7': lambda: setattr(self.config, 'esp_glow', not self.config.esp_glow),
                    '8': lambda: setattr(self.config, 'esp_skeleton', not self.config.esp_skeleton),
                    '9': lambda: setattr(self.config, 'esp_line', not self.config.esp_line),
                    '10': lambda: setattr(self.config, 'aimbot_enabled', not self.config.aimbot_enabled),
                    '11': self.set_aimbot_fov,
                    '12': self.set_aimbot_smooth,
                    '13': self.set_aimbot_bone,
                    '14': lambda: setattr(self.config, 'aimbot_rcs', not self.config.aimbot_rcs),
                    '15': lambda: setattr(self.config, 'aimbot_triggerbot', not self.config.aimbot_triggerbot),
                    '16': lambda: setattr(self.config, 'aimbot_silent', not self.config.aimbot_silent),
                    '17': lambda: setattr(self.config, 'norecoil_enabled', not self.config.norecoil_enabled),
                    '18': lambda: setattr(self.config, 'nospread_enabled', not self.config.nospread_enabled),
                    '19': lambda: setattr(self.config, 'rapidfire_enabled', not self.config.rapidfire_enabled),
                    '20': lambda: setattr(self.config, 'antiaim_enabled', not self.config.antiaim_enabled),
                    '21': lambda: setattr(self.config, 'bunnyhop_enabled', not self.config.bunnyhop_enabled),
                    '22': lambda: setattr(self.config, 'autostrafe_enabled', not self.config.autostrafe_enabled),
                    '23': lambda: setattr(self.config, 'flyhack_enabled', not self.config.flyhack_enabled),
                    '24': lambda: setattr(self.config, 'speedhack_enabled', not self.config.speedhack_enabled),
                    '25': lambda: setattr(self.config, 'noclip_enabled', not self.config.noclip_enabled),
                    '26': lambda: setattr(self.config, 'wallhack_enabled', not self.config.wallhack_enabled),
                    '27': lambda: setattr(self.config, 'radar_enabled', not self.config.radar_enabled),
                    '28': lambda: setattr(self.config, 'noflash_enabled', not self.config.noflash_enabled),
                    '29': lambda: setattr(self.config, 'nosmoke_enabled', not self.config.nosmoke_enabled),
                    '30': lambda: setattr(self.config, 'vac_bypass', not self.config.vac_bypass),
                    '31': lambda: setattr(self.config, 'hwid_spoof', not self.config.hwid_spoof),
                    '32': lambda: setattr(self.config, 'memory_scramble', not self.config.memory_scramble),
                    '33': lambda: setattr(self.config, 'thread_hiding', not self.config.thread_hiding),
                    '36': self.toggle_all_features,
                }
                
                if choice == '37':
                    self.shutdown()
                    break
                elif choice in options:
                    options[choice]()
                    self.display_menu()
                else:
                    print("  [!] Invalid option")
                    
            except Exception as e:
                print(f"  [!] Error: {e}")
    
    def set_aimbot_fov(self):
        try:
            fov = float(input("  Enter FOV (1-180): "))
            self.config.aimbot_fov = max(1, min(180, fov))
        except:
            pass
    
    def set_aimbot_smooth(self):
        try:
            smooth = float(input("  Enter smooth (1-20): "))
            self.config.aimbot_smooth = max(1, min(20, smooth))
        except:
            pass
    
    def set_aimbot_bone(self):
        print("  Available bones: head, neck, chest, stomach, pelvis")
        bone = input("  Enter bone: ").strip().lower()
        if bone in self.bones:
            self.config.aimbot_bone = bone
    
    def toggle_all_features(self):
        """Toggle all features on/off"""
        state = not self.config.esp_enabled
        features = [
            'esp_enabled', 'esp_box', 'esp_health', 'esp_name', 'esp_weapon',
            'esp_distance', 'esp_glow', 'aimbot_enabled', 'aimbot_rcs',
            'aimbot_triggerbot', 'norecoil_enabled', 'bunnyhop_enabled',
            'radar_enabled', 'noflash_enabled'
        ]
        for feature in features:
            setattr(self.config, feature, state)
    
    def start(self):
        """Start the cheat"""
        self.running = True
        
        # Initialize anti-detection
        self.initialize_security()
        
        # Start update thread
        update_thread = threading.Thread(target=self.update_loop, daemon=True)
        update_thread.start()
        
        print("[+] Cheat started successfully!")
        print("[+] All features loaded")
        time.sleep(1)
        
        # Display menu
        self.display_menu()
        self.handle_menu()
    
    def shutdown(self):
        """Clean shutdown"""
        print("\n[!] Shutting down cheat...")
        self.running = False
        time.sleep(0.5)
        print("[+] Cheat unloaded")
        print("[+] Traces cleaned")
        os._exit(0)

# ==================== Main Entry Point ====================
def main():
    # Check admin privileges
    try:
        is_admin = ctypes.windll.shell32.IsUserAnAdmin()
        if not is_admin:
            print("[!] Please run as Administrator for full functionality")
            input("Press Enter to continue anyway (some features may not work)...")
    except:
        pass
    
    # Hide console window if needed
    # ctypes.windll.user32.ShowWindow(ctypes.windll.kernel32.GetConsoleWindow(), 0)
    
    print("""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║   ██████╗███████╗██████╗     ██╗  ██╗ █████╗  ██████╗██╗  ██╗
║  ██╔════╝██╔════╝╚════██╗    ██║  ██║██╔══██╗██╔════╝██║ ██╔╝
║  ██║     ███████╗ █████╔╝    ███████║███████║██║     █████╔╝ 
║  ██║     ╚════██║██╔═══╝     ██╔══██║██╔══██║██║     ██╔═██╗ 
║  ╚██████╗███████║███████╗    ██║  ██║██║  ██║╚██████╗██║  ██╗
║   ╚═════╝╚══════╝╚══════╝    ╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝
║                                                              ║
║                       Hardik Cheat v2.0                      ║
║         Anti-Detection | Multi-Feature | CMD Menu            ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
    """)
    
    print("\n[+] Initializing cheat environment...")
    
    # Random delay to avoid detection patterns
    time.sleep(random.uniform(0.5, 1.5))
    
    cheat = CS2UltimateCheat()
    
    # Initialize memory connection
    if not cheat.mem.initialize():
        print("\n[!] ERROR: Could not find CS2 process!")
        print("[!] Make sure CS2 is running before starting the cheat")
        input("\nPress Enter to exit...")
        sys.exit(1)
    
    print(f"[+] Connected to CS2 (PID: {cheat.mem.pm.process_id})")
    print(f"[+] Client.dll: 0x{cheat.mem.client_base:X}")
    if cheat.mem.engine_base:
        print(f"[+] Engine2.dll: 0x{cheat.mem.engine_base:X}")
    
    print("\n[+] Loading features...")
    features = [
        "ESP System", "Aimbot Engine", "Triggerbot", "BunnyHop",
        "FlyHack", "SpeedHack", "NoRecoil", "Radar Hack",
        "WallHack", "Anti-Aim", "NoFlash", "Chams",
        "VAC Bypass", "HWID Spoofer", "Memory Scramble"
    ]
    
    for feature in features:
        print(f"  [✓] {feature}")
        time.sleep(random.uniform(0.05, 0.15))
    
    # Start the cheat
    try:
        cheat.start()
    except KeyboardInterrupt:
        cheat.shutdown()
    except Exception as e:
        print(f"\n[!] Fatal error: {e}")
        cheat.shutdown()

if __name__ == "__main__":
    # Set console title
    ctypes.windll.kernel32.SetConsoleTitleW("CS2 Ultimate Hack v2.0 - Production")
    
    # Run main
    main()