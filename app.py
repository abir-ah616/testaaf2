import threading;import jwt;import random;import json;import requests;import google.protobuf;from datetime import datetime;import base64;import logging;import re;import socket;import os;import binascii;import sys;import psutil;import time;from important_zitado import*;from time import sleep;from google.protobuf.timestamp_pb2 import Timestamp;from google.protobuf.json_format import MessageToJson;from protobuf_decoder.protobuf_decoder import Parser;from threading import Thread;from Crypto.Cipher import AES;from Crypto.Util.Padding import pad, unpad; import httpx;import urllib3; import MajorLoginRes_pb2;import psutil;import jwt_generator_pb2;import MajorLoginRes_pb2;import psutil
####################################
#FUCK SSL BY GOD JEXAR
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
tempid = None
sent_inv = False
start_par = False
pleaseaccept = False
nameinv = "none"
idinv = 0
senthi = False
statusinfo = False
tempdata1 = None
tempdata = None
leaveee = False
leaveee1 = False
data22 = None
isroom = False
isroom2 = False
paylod_token1 = "3a07312e3131342e32aa01026172b201203535656437353966636639346638353831336535376232656338343932663563ba010134ea0140366662376664656638363538666430333137346564353531653832623731623231646238313837666130363132633865616631623633616136383766316561659a060134a2060134ca03203734323862323533646566633136343031386336303461316562626665626466"
freefire_version = "ob50"
client_secret = "2ee44819e9b4598845141067b281621874d0d5d7af9d8f7e00c1e54715b7d1e3"
chat_ip = "202.81.106.94"
chat_port = 39698
key2 = "projects_xxx_3ei93k_codex_xdfox" # This seems like an API key, left as is.
#━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
def encrypt_packet(plain_text, key, iv):
    plain_text = bytes.fromhex(plain_text)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    cipher_text = cipher.encrypt(pad(plain_text, AES.block_size))
    return cipher_text.hex()
    
def gethashteam(hexxx):
    a = zitado_get_proto(hexxx)
    if not a:
        raise ValueError("Invalid hex format or empty response from zitado_get_proto")
    data = json.loads(a)
    return data['5']['7']
def getownteam(hexxx):
    a = zitado_get_proto(hexxx)
    if not a:
        raise ValueError("Invalid hex format or empty response from zitado_get_proto")
    data = json.loads(a)
    return data['5']['1']

def get_player_status(packet):
    json_result = get_available_room(packet)
    parsed_data = json.loads(json_result)

    if "5" not in parsed_data or "data" not in parsed_data["5"]:
        return "OFFLINE"

    json_data = parsed_data["5"]["data"]

    if "1" not in json_data or "data" not in json_data["1"]:
        return "OFFLINE"

    data = json_data["1"]["data"]

    if "3" not in data:
        return "OFFLINE"

    status_data = data["3"]

    if "data" not in status_data:
        return "OFFLINE"

    status = status_data["data"]

    if status == 1:
        return "SOLO"
    
    if status == 2:
        if "9" in data and "data" in data["9"]:
            group_count = data["9"]["data"]
            countmax1 = data["10"]["data"]
            countmax = countmax1 + 1
            return f"INSQUAD ({group_count}/{countmax})"

        return "INSQUAD"
    
    if status in [3, 5]:
        return "INGAME"
    if status == 4:
        return "IN ROOM"
    
    if status in [6, 7]:
        return "IN SOCIAL ISLAND MODE .."

    return "NOTFOUND"
def get_idroom_by_idplayer(packet):
    json_result = get_available_room(packet)
    parsed_data = json.loads(json_result)
    json_data = parsed_data["5"]["data"]
    data = json_data["1"]["data"]
    idroom = data['15']["data"]
    return idroom
def get_leader(packet):
    json_result = get_available_room(packet)
    parsed_data = json.loads(json_result)
    json_data = parsed_data["5"]["data"]
    data = json_data["1"]["data"]
    leader = data['8']["data"]
    return leader
def fix_num(num):
    fixed = ""
    count = 0
    num_str = str(num)

    for char in num_str:
        if char.isdigit():
            count += 1
        fixed += char
        if count == 3:
            fixed += "[c]"
            count = 0  
    return fixed


def fix_word(num):
    fixed = ""
    count = 0
    
    for char in num:
        if char:
            count += 1
        fixed += char
        if count == 3:
            fixed += "[c]"
            count = 0  
    return fixed
    
def handle_asterisk_uid(number):
    if isinstance(number, str) and '***' in number:
        return number.replace('***', '106')
    return number
####################################

#Clan-info-by-clan-id
def Get_clan_info(clan_id):
    try:
        url = f"https://get-clan-info.vercel.app/get_clan_info?clan_id={clan_id}"
        res = requests.get(url)
        if res.status_code == 200:
            data = res.json()
            msg = f""" 
[11EAFD][b][c]
°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°
▶▶▶▶GUILD DETAILS◀◀◀◀
Achievements: {data['achievements']}\n\n
Balance : {fix_num(data['balance'])}\n\n
Clan Name : {data['clan_name']}\n\n
Expire Time : {fix_num(data['guild_details']['expire_time'])}\n\n
Members Online : {fix_num(data['guild_details']['members_online'])}\n\n
Regional : {data['guild_details']['regional']}\n\n
Reward Time : {fix_num(data['guild_details']['reward_time'])}\n\n
Total Members : {fix_num(data['guild_details']['total_members'])}\n\n
ID : {fix_num(data['id'])}\n\n
Last Active : {fix_num(data['last_active'])}\n\n
Level : {fix_num(data['level'])}\n\n
Rank : {fix_num(data['rank'])}\n\n
Region : {data['region']}\n\n
Score : {fix_num(data['score'])}\n\n
Timestamp1 : {fix_num(data['timestamp1'])}\n\n
Timestamp2 : {fix_num(data['timestamp2'])}\n\n
Welcome Message: {data['welcome_message']}\n\n
XP: {fix_num(data['xp'])}\n\n
°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°
[FFB300][b][c]BOT MADE BY GOD JEXAR! 
            """
            return msg
        else:
            msg = """
[11EAFD][b][c]
°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°
Failed to get info, please try again later!!

°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°°
[FFB300][b][c]BOT MADE BY GOD JEXAR! 
            """
            return msg
    except:
        pass
#GET INFO BY PLAYER ID
def get_player_info(player_id):
    url = f"https://projects-fox-apis.vercel.app/player_info?uid={player_id}&key={key2}"
    response = requests.get(url)    
    if response.status_code == 200:
        try:
            r = response.json()
            return {
                "Account Booyah Pass": f"{r.get('booyah_pass_level', 'N/A')}",
                "Account Create": f"{r.get('account_creation_date', 'N/A')}",
                "Account Level": f"{r.get('level', 'N/A')}",
                "Account Likes": f" {r.get('likes', 'N/A')}",
                "Name": f"{r.get('player_name', 'N/A')}",
                "UID": f" {r.get('player_id', 'N/A')}",
                "Account Region": f"{r.get('server', 'N/A')}",
                }
        except ValueError as e:
            pass
            return {
                "error": "Invalid JSON response"
            }
    else:
        pass
        return {
            "error": f"Failed to fetch data: {response.status_code}"
        }
#CHAT WITH AI
def talk_with_ai(question):
    url = f"https://princeaiapi.vercel.app/prince/api/v1/ask?key=prince&ask={question}"
    res = requests.get(url)
    if res.status_code == 200:
        data = res.json()
        msg = data["message"]["content"]
        return msg
    else:
        return "An error occurred while connecting to the server."
#SPAM REQUESTS
def spam_requests(player_id):
    # This URL now correctly points to the Flask app you provided
    url = f"http://127.0.0.1:5002/send_requests?uid={player_id}"
    try:
        res = requests.get(url, timeout=20) # Added a timeout
        if res.status_code == 200:
            data = res.json()
            # Return a more descriptive message based on the API's JSON response
            return f"API Status: Success [{data.get('success_count', 0)}] Failed [{data.get('failed_count', 0)}]"
        else:
            # Return the error status from the API
            return f"API Error: Status {res.status_code}"
    except requests.exceptions.RequestException as e:
        # Handle cases where the API isn't running or is unreachable
        print(f"Could not connect to spam API: {e}")
        return "Failed to connect to spam API."
####################################

# ** CORRECTED newinfo FUNCTION **
def newinfo(uid):
    # Base URL for the new API
    url = "https://jnl-tcp-info.vercel.app/player-info"
    # Parameters dictionary
    params = {'uid': uid}
    try:
        # Pass the parameters to requests.get()
        response = requests.get(url, params=params, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            # Check for a key field to confirm a valid response
            if "accountId" in data:
                return {"status": "ok", "data": data}
            else:
                # Handle cases where the API returns 200 but an error message
                return {"status": "error", "message": data.get("error", "Invalid ID or data not found.")}
        else:
            try:
                # Try to get a specific error message from the API response
                error_msg = response.json().get('error', f"API returned status {response.status_code}")
                return {"status": "error", "message": error_msg}
            except ValueError:
                # If the response is not JSON
                return {"status": "error", "message": f"API returned status {response.status_code}"}
    except requests.exceptions.RequestException as e:
        return {"status": "error", "message": f"Network error: {str(e)}"}
    except ValueError: 
        return {"status": "error", "message": "Invalid JSON response from API."}
	
#ADDING-100-LIKES-IN-24H
def send_likes(uid):
    try:
        # Attempt to connect to the Likes API with 30s timeout
        likes_api_response = requests.get(
            f"https://anixhlike.vercel.app/like?server_name=ind&uid={uid}&key=ANIXH",
            timeout=60
        )
        
        # Check if the API request was successful
        if likes_api_response.status_code == 200:
            api_json_response = likes_api_response.json()
            status = api_json_response.get("status", 0)

            if status == 1:  # ✅ Success case
                player_name = api_json_response.get('PlayerNickname', 'Unknown')
                likes_before = api_json_response.get('LikesbeforeCommand', 0)
                likes_after = api_json_response.get('LikesafterCommand', 0)
                likes_added = api_json_response.get('LikesGivenByAPI', 0)

                message = f"""
[C][B][00FFFF]‎═══⚡︎ Likes Status ⚡︎═══
[FFFFFF]❀️ Status: [00FF00]Likes Sent Successfully!

[FFFFFF]❀️ Player Name : [00FFFF]{player_name}  
[FFFFFF]❀️ Likes Added : [00FFFF]{likes_added}  
[FFFFFF]❀️ Likes Before : [00FFFF]{likes_before}  
[FFFFFF]❀️ Likes After : [00FFFF]{likes_after}  
[C][B][00FFFF]‎══════════════════
[C][B][FFD700]❀️ BOT BY GOD JEXAR! ❀️
                """

            elif status == 2:  # ❤️ Max Like / Daily Limit reached
                player_name = api_json_response.get("PlayerNickname", "Unknown")
                likes_now = api_json_response.get("LikesNow", 0)
                expire_date = api_json_response.get("expire_date", "N/A")
                message_text = api_json_response.get("message", "Daily limit reached.")

                message = f"""
[C][B][FF0000]═══❌ Likes Limit ❌═══

[FFFFFF]❀️ Player Name : [00FFFF]{player_name}  
[FFFFFF]❀️ Likes Now : [00FFFF]{likes_now}  
[FFFFFF]❀️ Expire Date : [00FFFF]{expire_date}  

[FFD700]⚠️ {message_text}
[FF0000]══════════════════
"""

            else:  # Unknown status
                message = f"""
[C][B][FF0000]═══❌ Likes Failed ❌═══

[FFFFFF]Could not add likes.
Reason: Unknown status returned by API.

(Status: {status})
[FF0000]══════════════════
"""

        else:
            # Handle API error response
            message = f"""
[C][B][FF0000]═══❌ API Error ❌═══
[FFFFFF]The Like API returned an error!
Status Code: {likes_api_response.status_code}
Please try again later.
[FF0000]══════════════════
"""

        return message

    except requests.exceptions.RequestException:
        # Handle connection errors
        return """
[C][B][FF0000]═══❌ API Connection Failed ❌═══
[FFFFFF]Could not connect to the Likes API.
Please make sure the API server is running.
[FF0000]════════════════════════
"""
    except Exception as e:
        # Catch unexpected errors
        return f"[FF0000]An unexpected error occurred: {str(e)}"
####################################
# [NEW] SEND VISIT FUNCTION FROM ZOBAYAR.PY
def send_visit(uid):
    """
    Sends a visit request to the specified API. Note: API URL seems to be for BD region in original file,
    but we will use it as requested. Functionality depends on the API itself.
    """
    try:
        visit_api_response = requests.get(f"https://visit-api-modx-v2.vercel.app/bd/{uid}", timeout=15)
        
        if visit_api_response.status_code == 200:
            api_data = visit_api_response.json()
            
            if api_data.get("success", 0) == 0:
                return (
                    f"[C][B][FF0000]═══❌ Visit Failed ❌═══\n"
                    f"[C][B][FFFFFF]Failed to send visits.\n(Daily Limit Reached or Invalid UID).\n"
                    f"[C][B][FF0000]══════════════════\n"
                )
            else:
                return (
                    f"[C][B][00FFFF]‎═══⚡︎ Visit Status ⚡︎═══\n"
                    f"[FFFFFF]❀️ Status: [00FF00]Visits Sent Successfully!\n\n"
                    f"[FFFFFF]❀️ Player Name : [00FFFF]{api_data.get('nickname', 'N/A')}\n"
                    f"[FFFFFF]❀️ Player ID : [00FFFF]{fix_num(uid)}\n"
                    f"[FFFFFF]❀️ Visits Sent : [00FFFF]{api_data.get('success', 'N/A')}\n"
                    f"[FFFFFF]❀️ Player Level : [00FFFF]{api_data.get('level', 'N/A')}\n"
                    f"[C][B][00FFFF]‎══════════════════\n"
                    f"[C][B][FFD700]❀️ BOT BY GOD JEXAR!  ❀️\n"
                )
        else:
            return (
                f"[C][B][FF0000]═══❌ API Error ❌═══\n"
                f"[C][B][FFFFFF]Visit API Error! Status Code: {visit_api_response.status_code}\n"
                f"[C][B][FFFFFF]Please check if the API is running correctly.\n"
                f"[C][B][FF0000]══════════════════"
            )
    except requests.exceptions.RequestException as e:
        return f"[FF0000]Failed to connect to Visit API: {e}"
####################################
#CHECK ACCOUNT IS BANNED
def check_banned_status(player_id):
    url = f"http://amin-team-api.vercel.app/check_banned?player_id={player_id}"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return data  
        else:
            return {"error": f"Failed to fetch data. Status code: {response.status_code}"}
    except Exception as e:
        return {"error": str(e)}
####################################
def Encrypt(number):
    try:
        number = int(number)
        encoded_bytes = []
        while True:
            byte = number & 0x7F
            number >>= 7
            if number:
                byte |= 0x80
            encoded_bytes.append(byte)
            if not number:
                break
        return bytes(encoded_bytes).hex()
    except:
        restart_program()
#############CLASS RANDOM###########
def  generate_random_word():
    word_list = [
        "XNXXX", "ZBI", "GODJEXAR", "NIKMOK",
        "PUSSY", "FUCK YOU", "fuke_any_team", "FUCK_YOUR_MOM", "PORNO",
        "FUCK YOUR MOTHER", "FUCK_YOUR_SISTER", "MOROCCO", "kissss omkk", "YOUR_MOM_PINK_PUSSY",
        "WAAA DAK W9", "ZAMLLL", "YANA9CH", "9WAD", "YOUR_ASS_IS_BIG",
        "PUSSY", "I_FUCK_YOU", "SIT_DOWN_PIMP", "AHHH", "DIMA RAJA",
        "FAILED_STREAMER", "GODJEXAR", "GAY", "YOUR_ASS_IS_PINK", "YOUR_PUSSY_IS_BEAUTIFUL",
        "HAHAHAHAHAHA", "YOUR_PUSSY_IS_PINK", "I_WILL_FUCK_YOU", "EAT_IT_PIMP", "HEY_BITCH",
        "MY_DICK", "STRONG_PUSSY", "PUSSY", "GO_FUCK_YOURSELF", "LOSER",
        "HEY_WHORE", "MY_BITCH", "PUSSY", "FUCK_YOU_UP", "YOUR_PUSSY",
        "LOSER", "FUCK_YOU", "FUCK_YOUR_MOM_SLANG", "FUCK_YOUR_MOM_SLANG2", "I_WILL_JERK_OFF_ON_YOU", "LICKER", " GODJEXAR", "TELEGRAM:@S_DD_F"
    ]

    return random.choice(word_list)
def generate_random_color():
	color_list = [
    "[00FF00][b][c]",
    "[FFDD00][b][c]",
    "[3813F3][b][c]",
    "[FF0000][b][c]",
    "[0000FF][b][c]",
    "[FFA500][b][c]",
    "[DF07F8][b][c]",
    "[11EAFD][b][c]",
    "[DCE775][b][c]",
    "[A8E6CF][b][c]",
    "[7CB342][b][c]",
    "[FF0000][b][c]",
    "[FFB300][b][c]",
    "[90EE90][b][c]",
    "[FF4500][b][c]",
    "[FFD700][b][c]",
    "[32CD32][b][c]",
    "[87CEEB][b][c]",
    "[9370DB][b][c]",
    "[FF69B4][b][c]",
    "[8A2BE2][b][c]",
    "[00BFFF][b][c]",
    "[1E90FF][b][c]",
    "[20B2AA][b][c]",
    "[00FA9A][b][c]",
    "[008000][b][c]",
    "[FFFF00][b][c]",
    "[FF8C00][b][c]",
    "[DC143C][b][c]",
    "[FF6347][b][c]",
    "[FFA07A][b][c]",
    "[FFDAB9][b][c]",
    "[CD853F][b][c]",
    "[D2691E][b][c]",
    "[BC8F8F][b][c]",
    "[F0E68C][b][c]",
    "[556B2F][b][c]",
    "[808000][b][c]",
    "[4682B4][b][c]",
    "[6A5ACD][b][c]",
    "[7B68EE][b][c]",
    "[8B4513][b][c]",
    "[C71585][b][c]",
    "[4B0082][b][c]",
    "[B22222][b][c]",
    "[228B22][b][c]",
    "[8B008B][b][c]",
    "[483D8B][b][c]",
    "[556B2F][b][c]",
    "[800000][b][c]",
    "[008080][b][c]",
    "[000080][b][c]",
    "[800080][b][c]",
    "[808080][b][c]",
    "[A9A9A9][b][c]",
    "[D3D3D3][b][c]",
    "[F0F0F0][b][c]"
]
	random_color = random.choice(color_list)
	return  random_color
def get_random_avatar():
    avatar_list = [
        '902050001', '902050002', '902050003', '902039016', '902050004', 
        '902047011', '902047010', '902049015', '902050006', '902049020',
    ]
    return random.choice(avatar_list)
#━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
#GET AVAILABLE ROOM
def get_available_room(input_text):
    try:
        parsed_results = Parser().parse(input_text)
        parsed_results_objects = parsed_results
        parsed_results_dict = parse_results(parsed_results_objects)
        json_data = json.dumps(parsed_results_dict)
        return json_data
    except Exception as e:
        print(f"error {e}")
        return None
#PARSE RESULTS
def parse_results(parsed_results):
    result_dict = {}
    for result in parsed_results:
        field_data = {}
        field_data["wire_type"] = result.wire_type
        if result.wire_type == "varint":
            field_data["data"] = result.data
        if result.wire_type == "string":
            field_data["data"] = result.data
        if result.wire_type == "bytes":
            field_data["data"] = result.data
        elif result.wire_type == "length_delimited":
            field_data["data"] = parse_results(result.data.results)
        result_dict[result.field] = field_data
    return result_dict
#DECODE TO HEX
def dec_to_hex(ask):
    ask_result = hex(ask)
    final_result = str(ask_result)[2:]
    if len(final_result) == 1:
        final_result = "0" + final_result
    return final_result
#ENCODE MESSAGE
def encrypt_message(plaintext):
    key = b'Yg&tc%DEuh6%Zc^8'
    iv = b'6oyZDr22E3ychjM%'
    cipher = AES.new(key, AES.MODE_CBC, iv)
    padded_message = pad(plaintext, AES.block_size)
    encrypted_message = cipher.encrypt(padded_message)
    return binascii.hexlify(encrypted_message).decode('utf-8')
#ENCODE API
def encrypt_api(plain_text):
    plain_text = bytes.fromhex(plain_text)
    key = bytes([89, 103, 38, 116, 99, 37, 68, 69, 117, 104, 54, 37, 90, 99, 94, 56])
    iv = bytes([54, 111, 121, 90, 68, 114, 50, 50, 69, 51, 121, 99, 104, 106, 77, 37])
    cipher = AES.new(key, AES.MODE_CBC, iv)
    cipher_text = cipher.encrypt(pad(plain_text, AES.block_size))
    return cipher_text.hex()
####################################
def extract_jwt_from_hex(hex):
    byte_data = binascii.unhexlify(hex)
    message = jwt_generator_pb2.Garena_420()
    message.ParseFromString(byte_data)
    json_output = MessageToJson(message)
    token_data = json.loads(json_output)
    return token_data
def format_timestamp(timestamp):
    return datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')
####################################
def restart_program():
    print("Restarting program due to an error or request...")
    p = psutil.Process(os.getpid())
    open_files = p.open_files()
    connections = psutil.net_connections()
    for handler in open_files:
        try:
            os.close(handler.fd)
        except Exception:
            pass            
    for conn in connections:
        try:
            conn.close()
        except Exception:
            pass
    python = sys.executable
    os.execl(python, python, *sys.argv)
#━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
class FF_CLIENT(threading.Thread):
    def __init__(self, id, password):
        super().__init__()
        self.id = id
        self.password = password
        self.key = None
        self.iv = None
        self.get_tok()

    def parse_my_message(self, serialized_data):
        try:
            MajorLogRes = MajorLoginRes_pb2.MajorLoginRes()
            MajorLogRes.ParseFromString(serialized_data)
            key = MajorLogRes.ak
            iv = MajorLogRes.aiv
            if isinstance(key, bytes):
                key = key.hex()
            if isinstance(iv, bytes):
                iv = iv.hex()
            self.key = key
            self.iv = iv
            print(f"Key: {self.key} | IV: {self.iv}")
            return self.key, self.iv
        except Exception as e:
            print(f"{e}")
            return None, None

    def encrypt_packet_cbc(self, data):
        key, iv = self.key, self.iv
        try:
            key = key if isinstance(key, bytes) else bytes.fromhex(key)
            iv = iv if isinstance(iv, bytes) else bytes.fromhex(iv)
            data = bytes.fromhex(data)
            cipher = AES.new(key, AES.MODE_CBC, iv)
            cipher_text = cipher.encrypt(pad(data, AES.block_size))
            return cipher_text.hex()
        except Exception as e:
            print(f"Error in encrypt_packet_cbc: {e}")

    def _build_final_packet(self, prefix, encrypted_packet_hex):
        """Internal helper to build the final packet with the correct length header."""
        header_length = len(encrypted_packet_hex) // 2
        header_length_hex = dec_to_hex(header_length)

        if len(header_length_hex) <= 2:
            padding = "0" * (2 - len(header_length_hex))
            return f"{prefix}000000{padding}{header_length_hex}{encrypted_packet_hex}"
        elif len(header_length_hex) == 3:
            return f"{prefix}00000{header_length_hex}{encrypted_packet_hex}"
        elif len(header_length_hex) == 4:
            return f"{prefix}0000{header_length_hex}{encrypted_packet_hex}"
        elif len(header_length_hex) == 5:
            return f"{prefix}000{header_length_hex}{encrypted_packet_hex}"
        else:
            raise ValueError("Packet header length is too large.")

    # New function added from ZOBAYAR's dependencies for /go and /lag commands
    def join_by_team_code(self, sock, room_id):
        room_id_hex = ''.join(format(ord(c), 'x') for c in room_id)
        # Using a generic packet structure, assuming IND region compatibility
        packet = f"080412b705220701090a0b1219202a07{room_id_hex}300640014ae9040a8001303946454133424438453839323231443032303331423031313131313030303230303239303030323030323530303032353442383542303530393030303033423431373232393134323230313034303631343034376462626236636163626536363734373436356530303030303066663037303930353065313262636665363810dd011abf03755154571b08004d000c0950090c560c0b0857015a0f020f5d5009085657570c0b075d0f04080809120208440b0c0000080b5101060f0f060e5c010d0d5406560c0b0b0a5b005b0d0505000d1b020a445e5b0f026270697b636b5c606d4e5e437470517d5900665b5a04010e1a094f7c575b4a5178697f480878760e50606b585259697b077e5b605c4e0d12020a446b5e08610b4f465651546b465208740a7b436940780d7d4b561d610413094f684e54574a516a75547660484172750f5a7a416547540a6c4453080f1b08084d014e4c457c41066a1649485f08490413705b7e4f7a567f5e5c590005110b455e5e79760d0a775246005f52024751745148407c096f5d69794b750e1b0a4e6c747840625c7f415e6c1d6d5f081e02007f477f7d640e7e56567e041b50575654515e1f43564a5b5c565e5d484d595e5d5854525a5c534c584c57037a015571555b545267095c6b6001017504794d6273524c765c051b0b4460037b0b4161764108487151694972606b426b75440a7c415b045205100d44540e4d6a697a4a55747c41730b6f5f487a61597d68537369745d520e1a0c4f505d037d7a7203410c77716a69536c7f755363746b667c736860600d22047c575755300b3a091d6d647370687a1d144208312e3130382e3134480350015a0c0a044944433110761a024d455a0d0a04494443321084011a024d455a0d0a044944433310d7011a024d456a02656e8201024f52"
        encrypted_packet = self.encrypt_packet_cbc(packet)
        final_packet = self._build_final_packet("0515", encrypted_packet)
        sock.send(bytes.fromhex(final_packet))
            
    def spam_room(self, idroom, idplayer):
        fields = {
            1: 78,
            2: {
                1: int(idroom),
                2: f"{generate_random_color()}{generate_random_word()}",
                4: 330,
                5: 6000,
                6: 201,
                10: int(get_random_avatar()),
                11: int(idplayer),
                12: 1
            }
        }
        packet = create_protobuf_packet(fields).hex()
        encrypted_packet = self.encrypt_packet_cbc(packet)
        final_packet = self._build_final_packet("0E15", encrypted_packet)
        return bytes.fromhex(final_packet)

    def send_squad(self, idplayer):
        fields = {
            1: 33,
            2: {
                1: int(idplayer),
                2: "IND",
                3: 1,
                4: 1,
                7: 330,
                8: 19459,
                9: 100,
                12: 1,
                16: 1,
                17: {
                2: 94,
                6: 11,
                8: "1.109.5",
                9: 3,
                10: 2
                },
                18: 201,
                23: {
                2: 1,
                3: 1
                },
                24: int(get_random_avatar()),
                26: {},
                28: {}
            }
        }
        packet = create_protobuf_packet(fields).hex()
        encrypted_packet = self.encrypt_packet_cbc(packet)
        final_packet = self._build_final_packet("0515", encrypted_packet)
        return bytes.fromhex(final_packet)

    def start_autooo(self):
        fields = {
        1: 9,
        2: {
            1: 10853443433 # Assuming this is a placeholder/static ID
        }
        }
        packet = create_protobuf_packet(fields).hex()
        encrypted_packet = self.encrypt_packet_cbc(packet)
        final_packet = self._build_final_packet("0515", encrypted_packet)
        return bytes.fromhex(final_packet)

    def invite_skwad(self, idplayer):
        fields = {
        1: 2,
        2: {
            1: int(idplayer),
            10: int(get_random_avatar()),
            2: "IND",
            4: 1
        }
        }
        packet = create_protobuf_packet(fields).hex()
        encrypted_packet = self.encrypt_packet_cbc(packet)
        final_packet = self._build_final_packet("0515", encrypted_packet)
        return bytes.fromhex(final_packet)

    def request_skwad(self, idplayer):
        fields = {
        1: 33,
        2: {
            1: int(idplayer),
            2: "IND",
            3: 1,
            4: 1,
            7: 330,
            8: 19459,
            9: 100,
            12: 1,
            16: 1,
            17: {
            2: 94,
            6: 11,
            8: "1.109.5",
            9: 3,
            10: 2
            },
            18: 201,
            23: {
            2: 1,
            3: 1
            },
            24: int(get_random_avatar()),
            26: {},
            28: {}
        }
        }
        packet = create_protobuf_packet(fields).hex()
        encrypted_packet = self.encrypt_packet_cbc(packet)
        final_packet = self._build_final_packet("0515", encrypted_packet)
        return bytes.fromhex(final_packet)

    def skwad_maker(self):
        fields = {
        1: 1,
        2: {
            2: "\u0001",
            3: 1,
            4: 1,
            5: "en",
            9: 1,
            11: 1,
            13: 1,
            14: {
            2: 5756,
            6: 11,
            8: "1.109.5",
            9: 3,
            10: 2
            },
        }
        }
        packet = create_protobuf_packet(fields).hex()
        encrypted_packet = self.encrypt_packet_cbc(packet)
        final_packet = self._build_final_packet("0515", encrypted_packet)
        return bytes.fromhex(final_packet)

    def changes(self, num):
        fields = {
        1: 17,
        2: {
            1: 11516784163, # Assuming this is a placeholder/static ID
            2: 1,
            3: int(num),
            4: 62,
            5: "\u001a",
            8: 5,
            13: 329
        }
        }
        packet = create_protobuf_packet(fields).hex()
        encrypted_packet = self.encrypt_packet_cbc(packet)
        final_packet = self._build_final_packet("0515", encrypted_packet)
        return bytes.fromhex(final_packet)
   
    def leave_s(self):
        fields = {
        1: 7,
        2: {
            1: 10853443433 # Assuming this is a placeholder/static ID
        }
        }
        packet = create_protobuf_packet(fields).hex()
        encrypted_packet = self.encrypt_packet_cbc(packet)
        final_packet = self._build_final_packet("0515", encrypted_packet)
        return bytes.fromhex(final_packet)

    def leave_room(self, idroom):
        fields = {
        1: 6,
        2: {
            1: int(idroom)
        }
        }
        packet = create_protobuf_packet(fields).hex()
        encrypted_packet = self.encrypt_packet_cbc(packet)
        final_packet = self._build_final_packet("0E15", encrypted_packet)
        return bytes.fromhex(final_packet)

    def stauts_infoo(self, idd):
        fields = {
        1: 7,
        2: {
            1: 10853443433
        }
        }
        packet = create_protobuf_packet(fields).hex()
        encrypted_packet = self.encrypt_packet_cbc(packet)
        final_packet = self._build_final_packet("0515", encrypted_packet)
        return bytes.fromhex(final_packet)

    def GenResponsMsg(self, Msg):
        fields = {
        1: 1,
        2: {
            1: 13504672753,#bot account id
            2: 3040282538,#clan id
            3: 1,
            4: str(Msg),
            5: int(datetime.now().timestamp()),
            9: {
            1: "fo",
            2: int(get_random_avatar()),
            4: 330,
            8: "OK",
            10: 1,
            11: 1
            },
            10: "en",
            13: {
            1: "https://lh3.googleusercontent.com/a/ACg8ocL7eKRT-gDmquqmXjHGRbWqFBQmcNgB_nTfeicGt61c-PndxQ=s96-c",
            2: 1,
            3: 1
            },
            14: {}
        }
        }
        packet = create_protobuf_packet(fields).hex()
        encrypted_packet = self.encrypt_packet_cbc(packet)
        final_packet = self._build_final_packet("1215", encrypted_packet)
        return bytes.fromhex(final_packet)

    def createpacketinfo(self, idddd):
        ida = Encrypt(idddd)
        packet = f"080112090A05{ida}1005"
        encrypted_packet = self.encrypt_packet_cbc(packet)
        final_packet = self._build_final_packet("0F15", encrypted_packet)
        return bytes.fromhex(final_packet)
                        
    def accept_sq(self, hashteam, idplayer, ownerr):
        fields = {
        1: 4,
        2: {
            1: int(ownerr),
            3: int(idplayer),
            4: "\u0001\u0007\t\n\u0012\u0019\u001a ",
            8: 1,
            9: {
            2: 1393,
            4: "wW_T",
            6: 11,
            8: "1.109.5",
            9: 3,
            10: 2
            },
            10: hashteam,
            12: 1,
            13: "en",
            16: "OR"
        }
        }
        packet = create_protobuf_packet(fields).hex()
        encrypted_packet = self.encrypt_packet_cbc(packet)
        final_packet = self._build_final_packet("0515", encrypted_packet)
        return bytes.fromhex(final_packet)
    
    def info_room(self, idrooom):
        fields = {
        1: 1,
        2: {
            1: int(idrooom),
            3: {},
            4: 1,
            6: "en"
        }
        }
        packet = create_protobuf_packet(fields).hex()
        encrypted_packet = self.encrypt_packet_cbc(packet)
        final_packet = self._build_final_packet("0E15", encrypted_packet)
        return bytes.fromhex(final_packet)
                                
    def joinclanchat(self):
        fields = {
            1: 3,
            2: {
                1: 3040282538,#clan id
                2: 1,
                4: str("ePmhD9LbhkbScYkjiglmDQ"),#clan key
            }
        }
        packet = create_protobuf_packet(fields).hex()
        encrypted_packet = self.encrypt_packet_cbc(packet)
        final_packet = self._build_final_packet("1215", encrypted_packet)
        return bytes.fromhex(final_packet)

    def joinclanchat1(self):
        fields = {
        1: 3,
        2: {
            2: 5,
            3: "en"
        }
        }
        packet = create_protobuf_packet(fields).hex()
        encrypted_packet = self.encrypt_packet_cbc(packet)
        final_packet = self._build_final_packet("1215", encrypted_packet)
        return bytes.fromhex(final_packet)

    def sockf1(self, tok, host, port, packet, key, iv):
        global socket_client
        global sent_inv
        global tempid
        global start_par
        global clients
        global pleaseaccept
        global tempdata1
        global nameinv
        global idinv
        global senthi
        global statusinfo
        global tempdata
        global data22
        global leaveee
        global isroom
        global isroom2
        socket_client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        port = int(port)

        socket_client.connect((host,port))
        print(f" Con port {port} Host {host} ")
        print(tok)
        socket_client.send(bytes.fromhex(tok))
        while True:
            data2 = socket_client.recv(9999)
            print(data2)
            if "0500" in data2.hex()[0:4] and len(data2.hex()) > 30:
                if sent_inv == True:
                    accept_packet = f'08{data2.hex().split("08", 1)[1]}'
                    print(accept_packet)
                    print(tempid)
                    aa = gethashteam(accept_packet)
                    ownerid = getownteam(accept_packet)
                    print(ownerid)
                    print(aa)
                    ss = self.accept_sq(aa, tempid, int(ownerid))
                    socket_client.send(ss)
                    sleep(1)
                    startauto = self.start_autooo()
                    socket_client.send(startauto)
                    start_par = False
                    sent_inv = False
            if data2 == b"":                
                print("Connection closed by remote host")
                return # Exit the thread if connection is lost

            if "0600" in data2.hex()[0:4] and len(data2.hex()) > 700:
                    accept_packet = f'08{data2.hex().split("08", 1)[1]}'
                    kk = get_available_room(accept_packet)
                    parsed_data = json.loads(kk)
                    print(parsed_data)
                    idinv = parsed_data["5"]["data"]["1"]["data"]
                    nameinv = parsed_data["5"]["data"]["3"]["data"]
                    senthi = True
            if "0f00" in data2.hex()[0:4]:
                packett = f'08{data2.hex().split("08", 1)[1]}'
                print(packett)
                kk = get_available_room(packett)
                parsed_data = json.loads(kk)
                
                asdj = parsed_data["2"]["data"]
                tempdata = get_player_status(packett)
                if asdj == 15:
                    if tempdata == "-OFFLINE":
                        tempdata = f"-THE ID IS {tempdata}"
                    else:
                        idplayer = parsed_data["5"]["data"]["1"]["data"]["1"]["data"]
                        idplayer1 = fix_num(idplayer)
                        if tempdata == "IN ROOM":
                            idrooom = get_idroom_by_idplayer(packett)
                            idrooom1 = fix_num(idrooom)
                            
                            tempdata = f"❀️ ID : {idplayer1}\n❀️ status : {tempdata}\n❀️ ID ROOM : {idrooom1}"
                            data22 = packett
                            print(data22)
                            
                        if "INSQUAD" in tempdata:
                            idleader = get_leader(packett)
                            idleader1 = fix_num(idleader)
                            tempdata = f"❀️ ID : {idplayer1}\n❀️ STATUS : {tempdata}\n❀️ LEADER ID : {idleader1}"
                        else:
                            tempdata = f"❀️ ID : {idplayer1}\n❀️ STATUS : {tempdata}"
                    statusinfo = True 

                    print(data2.hex())
                    print(tempdata)
                
                    

                else:
                    pass
            if "0e00" in data2.hex()[0:4]:
                packett = f'08{data2.hex().split("08", 1)[1]}'
                print(packett)
                kk = get_available_room(packett)
                parsed_data = json.loads(kk)
                idplayer1 = fix_num(idplayer)
                asdj = parsed_data["2"]["data"]
                tempdata1 = get_player_status(packett)
                if asdj == 14:
                    nameroom = parsed_data["5"]["data"]["1"]["data"]["2"]["data"]
                    
                    maxplayer = parsed_data["5"]["data"]["1"]["data"]["7"]["data"]
                    maxplayer1 = fix_num(maxplayer)
                    nowplayer = parsed_data["5"]["data"]["1"]["data"]["6"]["data"]
                    nowplayer1 = fix_num(nowplayer)
                    tempdata1 = f"{tempdata}\nRoom name : {nameroom}\nMax player : {maxplayer1}\nLive player : {nowplayer1}"
                    print(tempdata1)
                    
            if data2 == b"":
                
                print("Connection closed by remote host")
                return # Exit the thread
#━━━━━━━━━━━━━━━━━━━
    def connect(self, tok, host, port, packet, key, iv):
        global clients, socket_client, sent_inv, tempid, leaveee, start_par, nameinv, idinv, senthi, statusinfo, tempdata, pleaseaccept, tempdata1, data22
        clients = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        port = int(port)
        clients.connect((host, port))
        clients.send(bytes.fromhex(tok))
        
        thread = threading.Thread(target=self.sockf1, args=(tok, chat_ip, chat_port, "anything", key, iv))
        threads.append(thread)
        thread.start()        
        
        clients.send(self.joinclanchat())
        
        try:
            while True:
                data = clients.recv(9999)
                if data == b"":
                    print("Connection closed by remote host. Breaking loop.")
                    break
                
                if senthi == True:
                    clients.send(self.GenResponsMsg(f"""[C][B]Hello, thanks for accepting the friend request. Send an emoji to know what to do. ❀️"""))
                    senthi = False            
                
                if "1200" in data.hex()[0:4]:               
                    json_result = get_available_room(data.hex()[10:])
                    parsed_data = json.loads(json_result)
                    uid = parsed_data["5"]["data"]["1"]["data"]
                    if "8" in parsed_data["5"]["data"] and "data" in parsed_data["5"]["data"]["8"]:
                        uexmojiii = parsed_data["5"]["data"]["8"]["data"]
                        if uexmojiii != "DefaultMessageWithKey":
                            clients.send(self.GenResponsMsg(f"""[C][B][FFD700]⚡︎ Welcome to GOD JEXAR'S BOT ⚡︎\n\n[FFFFFF]To see all my commands, send:\n[00FFFF]/🗿help\n\n[FF00FF]❀️ Enjoy! ❀️"""))
####################################
                #SEND SKWAD 5 TO ID ->> COMMAND
                if "1200" in data.hex()[0:4] and b"/snd " in data:
                    try:
                        # LEAVE SQUAD BEFORE STARTING
                        leave_packet = self.leave_s()
                        socket_client.send(leave_packet)
                        time.sleep(1)

                        message = data.decode('utf-8', errors='ignore')
                        match = re.search(r'/snd\s+(\d+)', message)
                        iddd = int(match.group(1)) if match else 10414593349
                        
                        packetfinal = self.changes(4)
                        packetmaker = self.skwad_maker()
                        socket_client.send(packetmaker)
                        sleep(1)
                        socket_client.send(packetfinal)
                        invitess = self.invite_skwad(iddd)
                        socket_client.send(invitess)
                        iddd_fixed = fix_num(iddd)
                        clients.send(self.GenResponsMsg(f"""[00FFFF][b][c]═══⚡︎ Squad Invite ⚡︎═══\n[FFFFFF]6-Man squad has been opened and an invite sent to:\n❀️ Player ID: {iddd_fixed}\n[00FFFF][b][c]════════════════\n[FFD700][b][c]❀️ BOT BY GOD JEXAR!  ❀️"""))
                
                        sleep(5)
                        leavee = self.leave_s()
                        socket_client.send(leavee)
                    except Exception as e:
                        print(f"CRITICAL ERROR in /snd command: {e}. Restarting bot.")
                        clients.send(self.GenResponsMsg("[FF0000][b]❗ A critical error occurred. The bot will restart now.[/b]"))
                        restart_program()
####################################
                #MAKE SKWAD 3 ->> COMMAND
                if "1200" in data.hex()[0:4] and b"/3s" in data:
                    try:
                        # LEAVE SQUAD BEFORE STARTING
                        leave_packet = self.leave_s()
                        socket_client.send(leave_packet)
                        time.sleep(1)

                        json_result = get_available_room(data.hex()[10:])
                        parsed_data = json.loads(json_result)
                        packetmaker = self.skwad_maker()
                        socket_client.send(packetmaker)             
                        sleep(1)
                        packetfinal = self.changes(2)
                        iddd=parsed_data["5"]["data"]["1"]["data"]
                        socket_client.send(packetfinal)
                        invitess = self.invite_skwad(iddd)
                        socket_client.send(invitess)
                        if iddd:
                            clients.send(self.GenResponsMsg(f"""[00FFFF][b][c]═══⚡︎ Squad Invite Sent ⚡︎═══\n[FFFFFF]❀️ Accept the request quickly!\n[00FFFF][b][c]══════════════════\n[FFD700][b][c]❀️ BOT BY GOD JEXAR!  ❀️"""))
                        sleep(5)
                        leavee = self.leave_s()
                        socket_client.send(leavee)
                    except Exception as e:
                        print(f"CRITICAL ERROR in /3s command: {e}. Restarting bot.")
                        clients.send(self.GenResponsMsg("[FF0000][b]❗ A critical error occurred. The bot will restart now.[/b]"))
                        restart_program()
                #MAKE SKWAD 4 ->> COMMAND
                if "1200" in data.hex()[0:4] and b"/4s" in data:
                    try:
                        # LEAVE SQUAD BEFORE STARTING
                        leave_packet = self.leave_s()
                        socket_client.send(leave_packet)
                        time.sleep(1)

                        json_result = get_available_room(data.hex()[10:])
                        parsed_data = json.loads(json_result)
                        packetmaker = self.skwad_maker()
                        socket_client.send(packetmaker)             
                        sleep(1)
                        packetfinal = self.changes(3)
                        iddd=parsed_data["5"]["data"]["1"]["data"]
                        socket_client.send(packetfinal)
                        invitess = self.invite_skwad(iddd)
                        socket_client.send(invitess)
                        if iddd:
                            clients.send(self.GenResponsMsg(f"""[00FFFF][b][c]═══⚡︎ Squad Invite Sent ⚡︎═══\n[FFFFFF]❀️ Accept the request quickly!\n[00FFFF][b][c]══════════════════\n[FFD700][b][c]❀️ BOT BY GOD JEXAR!  ❀️"""))
                        sleep(5)
                        leavee = self.leave_s()
                        socket_client.send(leavee)
                    except Exception as e:
                        print(f"CRITICAL ERROR in /🗿4s command: {e}. Restarting bot.")
                        clients.send(self.GenResponsMsg("[FF0000][b]❗ A critical error occurred. The bot will restart now.[/b]"))
                        restart_program()
                #MAKE SKWAD 5 ->> COMMAND
                if "1200" in data.hex()[0:4] and b"/5s" in data:
                    try:
                        # LEAVE SQUAD BEFORE STARTING
                        leave_packet = self.leave_s()
                        socket_client.send(leave_packet)
                        time.sleep(1)

                        json_result = get_available_room(data.hex()[10:])
                        parsed_data = json.loads(json_result)
                        packetmaker = self.skwad_maker()
                        socket_client.send(packetmaker)             
                        sleep(1)
                        packetfinal = self.changes(4)
                        iddd=parsed_data["5"]["data"]["1"]["data"]
                        socket_client.send(packetfinal)
                        invitess = self.invite_skwad(iddd)
                        socket_client.send(invitess)
                        if iddd:
                            clients.send(self.GenResponsMsg(f"""[00FFFF][b][c]═══⚡︎ Squad Invite Sent ⚡︎═══\n[FFFFFF]❀️ Accept the request quickly!\n[00FFFF][b][c]══════════════════\n[FFD700][b][c]❀️ BOT BY GOD JEXAR!  ❀️"""))
                        sleep(5)
                        leavee = self.leave_s()
                        socket_client.send(leavee)
                    except Exception as e:
                        print(f"CRITICAL ERROR in /🗿5s command: {e}. Restarting bot.")
                        clients.send(self.GenResponsMsg("[FF0000][b]❗ A critical error occurred. The bot will restart now.[/b]"))
                        restart_program()
                   #MAKE SKWAD 6 ->> COMMAND
                if "1200" in data.hex()[0:4] and b"/6s" in data:
                    try:
                        # LEAVE SQUAD BEFORE STARTING
                        leave_packet = self.leave_s()
                        socket_client.send(leave_packet)
                        time.sleep(1)

                        json_result = get_available_room(data.hex()[10:])
                        parsed_data = json.loads(json_result)
                        packetmaker = self.skwad_maker()
                        socket_client.send(packetmaker)             
                        sleep(1)
                        packetfinal = self.changes(5)
                        iddd=parsed_data["5"]["data"]["1"]["data"]
                        socket_client.send(packetfinal)
                        invitess = self.invite_skwad(iddd)
                        socket_client.send(invitess)
                        if iddd:
                            clients.send(self.GenResponsMsg(f"""[00FFFF][b][c]═══⚡︎ Squad Invite Sent ⚡︎═══\n[FFFFFF]❀️ Accept the request quickly!\n[00FFFF][b][c]══════════════════\n[FFD700][b][c]❀️ BOT BY GOD JEXAR!  ❀️"""))
                        sleep(5)
                        leavee = self.leave_s()
                        socket_client.send(leavee)
                    except Exception as e:
                        print(f"CRITICAL ERROR in /🗿6s command: {e}. Restarting bot.")
                        clients.send(self.GenResponsMsg("[FF0000][b]❗ A critical error occurred. The bot will restart now.[/b]"))
                        restart_program()
####################################
                # GET PLAYER COMMAND
                if "1200" in data.hex()[0:4] and b"/inv " in data:
                    try:
                        # LEAVE SQUAD BEFORE STARTING
                        leave_packet = self.leave_s()
                        socket_client.send(leave_packet)
                        time.sleep(1)

                        raw_message = data.decode('utf-8', errors='ignore')
                        match = re.search(r'/inv\s+(\d+)', raw_message)
                        iddd = "10414593349" # Default ID
                        if match:
                            iddd = handle_asterisk_uid(match.group(1))
                
                        json_result = get_available_room(data.hex()[10:])
                        parsed_data = json.loads(json_result)
                        
                        uid = parsed_data["5"]["data"]["1"]["data"]
                        numsc = 5
                        packetmaker = self.skwad_maker()
                        socket_client.send(packetmaker)
                        sleep(1)
                        packetfinal = self.changes(numsc)
                        socket_client.send(packetfinal)
                        invitess = self.invite_skwad(iddd)
                        socket_client.send(invitess)
                        invitessa = self.invite_skwad(uid)
                        socket_client.send(invitessa)
                        
                        clients.send(self.GenResponsMsg(f"""[00FFFF][b][c]═══⚡︎ Squad Invite Sent ⚡︎═══\n[FFFFFF]❀️ Accept the request quickly!\n[00FFFF][b][c]══════════════════\n[FFD700][b][c]❀️ BOT BY GOD JEXAR!  ❀️"""))
                        
                        sleep(9)
                        leavee = self.leave_s()
                        socket_client.send(leavee)
                
                    except Exception as e:
                        print(f"CRITICAL ERROR in /🗿inv command: {e}. Restarting bot.")
                        clients.send(self.GenResponsMsg(f"[FF0000]❌ A critical error occurred. The bot will restart now."))
                        restart_program()

                # SPAM JOIN SKWAD COMMAND
                if "1200" in data.hex()[0:4] and b"/sm " in data:
                    try:
                        raw_message = data.decode('utf-8', errors='ignore')
                        match = re.search(r'/sm\s+(\d+)', raw_message)
                        iddd = 10414593349 # Default ID
                        if match:
                            iddd = int(handle_asterisk_uid(match.group(1)))
                
                        invskwad = self.request_skwad(iddd)
                        
                        for _ in range(30):
                            socket_client.send(invskwad)
                        
                        iddd_display = fix_num(iddd)
                        clients.send(self.GenResponsMsg(f"""[00FFFF][b][c]═══⚡︎ Spamming Join Requests ⚡︎═══\n[FFFFFF]Spam has been initiated for player:\n❀️ Player ID: {iddd_display}\n[00FFFF][b][c]══════════════════\n[FFD700][b][c]❀️ BOT BY GOD JEXAR!  ❀️"""))
                        
                        sleep(5)
                        leavee = self.leave_s()
                        socket_client.send(leavee)
                
                    except Exception as e:
                        print(f"CRITICAL ERROR in /🗿sm command: {e}. Restarting bot.")
                        clients.send(self.GenResponsMsg("[FF0000]❌ A critical error occurred. The bot will restart now."))
                        restart_program()

                # PLAYER STATUS COMMAND
                if "1200" in data.hex()[0:4] and b"/status " in data:
                    try:
                        raw_message = data.decode('utf-8', errors='ignore')
                        match = re.search(r'/status\s+(\d+)', raw_message)
                        player_id = "10414593349" # Default ID
                        if match:
                            player_id = handle_asterisk_uid(match.group(1))
                
                        packetmaker = self.createpacketinfo(player_id)
                        socket_client.send(packetmaker)
                        sleep(1)                
                        if statusinfo:
                            status_msg = f"[b][C][00FFFF]⚡︎ Player Status ⚡︎\n[FFFFFF]{tempdata}"
                            clients.send(self.GenResponsMsg(status_msg))
                            
                    except Exception as e:
                        print(f"Player Status Command Error: {e}")
                        clients.send(self.GenResponsMsg(f"[FF0000]❌ Error processing /🗿status request"))

####################################
                #CHECK ID ->> COMMAND
                if "1200" in data.hex()[0:4] and b"/check " in data:
                    try:
                        raw_message = data.decode('utf-8', errors='ignore')
                        match = re.search(r'/check\s+(\d+)', raw_message)
                        if not match:
                            clients.send(self.GenResponsMsg("[FF0000]Invalid format. Use: /🗿check UID"))
                            continue

                        player_id = handle_asterisk_uid(match.group(1))
                        clients.send(self.GenResponsMsg("[00FFFF]Connecting to ban API... Please wait. ❀️"))
                        banned_status = check_banned_status(player_id)
                        player_id_fixed = fix_num(player_id)
                        status = banned_status.get('status', 'Unknown')
                        player_name = banned_status.get('player_name', 'N/A')
                        response_message = f"""[00FFFF][b][c]═══⚡︎ Account Status ⚡︎═══\n[FFFFFF]❀️ Name: [FFD700]{player_name}\n[FFFFFF]❀️ ID : [FFD700]{player_id_fixed}\n[FFFFFF]❀️ Status: [FFD700]{status}\n[00FFFF][b][c]═════════════════\n[FFD700][b][c]❀️ BOT BY GOD JEXAR!  ❀️"""
                        clients.send(self.GenResponsMsg(response_message))
                    except Exception as e:
                        print(f"Processing Error: {e}")
                        clients.send(self.GenResponsMsg(f"[FF0000]❌ Error: Failed to process /🗿check command."))
####################################
                #GET ID REGION ->> COMMAND
                if "1200" in data.hex()[0:4] and b"/region " in data:
                    try:
                        raw_message = data.decode('utf-8', errors='ignore')
                        match = re.search(r'/region\s+(\d+)', raw_message)
                        if not match:
                            clients.send(self.GenResponsMsg("[FF0000]Invalid format. Use: /🗿region UID"))
                            continue
                        
                        player_id = handle_asterisk_uid(match.group(1))
                        clients.send(self.GenResponsMsg("[00FFFF]Fetching region info... Please wait. ❀️"))
                        
                        b = get_player_info(player_id)
                        player_id_fixed = fix_num(player_id)
                        response_message = f"""[00FFFF][b][c]═══⚡︎ Player Region ⚡︎═══\n[FFFFFF]❀️ Name : [FFD700]{b.get('Name', 'N/A')}\n[FFFFFF]❀️ ID : [FFD700]{player_id_fixed}\n[FFFFFF]❀️ Region : [FFD700]{b.get('Account Region', 'N/A')}\n[00FFFF][b][c]═════════════════\n[FFD700][b][c]❀️ BOT BY GOD JEXAR!  ❀️"""
                        clients.send(self.GenResponsMsg(response_message))
                    except Exception as e:
                        print(f"Error: {e}")
                        clients.send(self.GenResponsMsg(f"[FF0000]❌ Error processing /🗿region command."))
                            
                # SPAM FRIEND REQUESTS COMMAND
                if "1200" in data.hex()[0:4] and b"/spm " in data:
                    try:
                        raw_message = data.decode('utf-8', errors='ignore')
                        match = re.search(r'/spm\s+(\d+)', raw_message)
                        if not match:
                            clients.send(self.GenResponsMsg("[FF0000]Invalid format. Use: /🗿spm UID"))
                            continue
                            
                        player_id = handle_asterisk_uid(match.group(1))
                        clients.send(self.GenResponsMsg(f"[FFD700]Connecting to spam API for UID: {player_id}... ❀️"))

                        response_message = ""
                        try:
                            api_url = f"http://127.0.0.1:5002/send_requests?uid={player_id}"
                            response = requests.get(api_url, timeout=25)

                            if response.status_code == 200:
                                api_data = response.json()
                                success_count = api_data.get("success_count", 0)
                                failed_count = api_data.get("failed_count", 0)
                                
                                response_message = f"""[C][B][00FFFF]‎═══⚡︎ Spam Friend Requests ⚡︎═══\n[FFFFFF]❀️ API Response:\n\n[00FF00]✔️ Success: {success_count}\n[FF0000]❌ Failed: {failed_count}\n\n[FFFFFF]❀️ Target UID: {fix_num(player_id)}\n[C][B][00FFFF]‎═══════════════════\n[C][B][FFD700]❀️ BOT BY GOD JEXAR!  ❀️"""
                            else:
                                response_message = f"[FF0000]Error: Spam API returned status code {response.status_code}."
                        except requests.exceptions.RequestException as api_error:
                            print(f"SPAM API connection error: {api_error}")
                            response_message = "[FF0000]❌ Error: Could not connect to the local spam API. Make sure it is running on port 5002."
                        
                        clients.send(self.GenResponsMsg(response_message))
                    except Exception as e:
                        print(f"CRITICAL Processing Error in /🗿spm/ handler: {e}")
                        clients.send(self.GenResponsMsg("[FF0000]A critical error occurred processing /🗿spm."))
                # AI COMMAND
                if "1200" in data.hex()[0:4] and b"/ai " in data:
                    try:
                        clients.send(self.GenResponsMsg("[00FFFF]Connecting to AI... Please wait. ❀️"))
                        raw_message = data.decode('utf-8', errors='ignore')
                        match = re.search(r'/ai\s+(.+)', raw_message, re.DOTALL)

                        if not match:
                            clients.send(self.GenResponsMsg("[FF0000]❌ Please ask a question after /ai."))
                            continue
                        
                        question = handle_asterisk_uid(match.group(1))
                        ai_msg = talk_with_ai(question)
                        clients.send(self.GenResponsMsg(ai_msg))
                    except Exception as e:
                        print(f"AI Command Error: {e}")
                        clients.send(self.GenResponsMsg("[FF0000]❌ Error processing /🗿ai command."))

                # CLAN INFO COMMAND
                if "1200" in data.hex()[0:4] and b"/clan " in data:
                    try:
                        raw_message = data.decode('utf-8', errors='ignore')
                        match = re.search(r'/clan\s+(\d+)', raw_message)
                        clan_id = "3042834288" # Default ID
                        if match:
                            clan_id = handle_asterisk_uid(match.group(1))

                        clients.send(self.GenResponsMsg("[00FFFF]Fetching clan info... Please wait. ❀️"))
                        clan_info_msg = Get_clan_info(clan_id)
                        clients.send(self.GenResponsMsg(clan_info_msg))
                    except Exception as e:
                        print(f"Clan Processing Error: {e}")
                        clients.send(self.GenResponsMsg("[FF0000]❌ Error processing /🗿clan command."))

####################################
                if "1200" in data.hex()[0:4] and b"/room " in data:
                    try:
                        raw_message = data.decode('utf-8', errors='ignore')
                        match = re.search(r'/room\s+(\d+)', raw_message)
                        if not match:
                            clients.send(self.GenResponsMsg("[FF0000]❌ Please provide a player's ID after the command."))
                            continue

                        player_id = handle_asterisk_uid(match.group(1))
                        packetmaker = self.createpacketinfo(player_id)
                        socket_client.send(packetmaker)
                        sleep(0.5)

                        if "IN ROOM" in (tempdata or ""):
                            room_id = get_idroom_by_idplayer(data22)
                            clients.send(self.GenResponsMsg(f"[00FFFF]⚡︎ Spam Started ⚡︎\n[FFFFFF]Room message spam initiated for UID [FFD700]{fix_num(player_id)}❀️"))
                            
                            packetspam = self.spam_room(room_id, player_id)
                            for _ in range(10):
                                threading.Thread(target=socket_client.send, args=(packetspam,)).start()
                            
                            clients.send(self.GenResponsMsg(f"[00FF00]⚡︎ Spam Sent Successfully! ⚡︎"))
                        else:
                            clients.send(self.GenResponsMsg("[C][B][FF00FF]The player is not in a room. ❀️"))
                            
                    except Exception as e:
                        print(f"CRITICAL ERROR in /room command: {e}. Restarting bot.")
                        clients.send(self.GenResponsMsg("[FF0000]❌ A critical error occurred. The bot will restart now."))
                        restart_program()
####################################
                
                # ** FINAL CORRECTED /info COMMAND HANDLER **
                if "1200" in data.hex()[0:4] and b"/info " in data:
                    try:
                        raw_message = data.decode('utf-8', errors='ignore')
                        match = re.search(r'/info\s+(\d+)', raw_message)
                        
                        if not match:
                            clients.send(self.GenResponsMsg("[FF0000]Invalid format. Use: /🗿info <UID>"))
                            continue

                        uid = match.group(1)
                        sender_name = "Unknown User"
                        try:
                            json_result = get_available_room(data.hex()[10:])
                            parsed_data = json.loads(json_result)
                            sender_name = parsed_data.get('5', {}).get('data', {}).get('9', {}).get('data', {}).get('1', {}).get('data', 'Unknown User')
                        except:
                            pass

                        clients.send(self.GenResponsMsg(f"{generate_random_color()}Searching for UID {uid}... Please wait. ❀️"))
                        
                        info_response = newinfo(uid)
                        
                        if info_response.get('status') == "ok":
                            info = info_response['data']
                            
                            creation_date = "N/A"
                            try:
                                timestamp = int(info.get('AccountCreateTime', '0'))
                                creation_date = datetime.fromtimestamp(timestamp).strftime('%d %B %Y')
                            except (ValueError, TypeError):
                                pass

                            bio = info.get('signature', 'No Bio').replace("|", " ")

                            message_info_1 = (f"[C][FFD700]╒═══[b] ⚡︎ Account Info ⚡︎ [/b]═══╕\n"
                                f"[FFFFFF]❀️ Name: [00FFFF]{info.get('AccountName', 'N/A')}\n"
                                f"[FFFFFF]❀️ UID: [00FFFF]{fix_num(info.get('accountId', 'N/A'))}\n"
                                f"[FFFFFF]❀️ Bio: [00FFFF]{bio}\n"
                                f"[FFFFFF]❀️ Server: [00FFFF]{info.get('AccountRegion', 'N/A')}\n"
                                f"[FFFFFF]❀️ Level: [00FFFF]{info.get('AccountLevel', 'N/A')}\n"
                                f"[FFFFFF]❀️ Likes: [00FFFF]{fix_num(info.get('AccountLikes', 'N/A'))}\n"
                                f"[FFFFFF]❀️ EXP: [00FFFF]{fix_num(info.get('AccountEXP', 'N/A'))}\n"
                                f"[FFFFFF]❀️ Created: [00FFFF]{creation_date}\n"
                                f"[C][FFD700]╘══════════════════╛")
                            clients.send(self.GenResponsMsg(message_info_1))
                            time.sleep(1) 

                            guild_info_msg = "\n[C][FF0000]Player is not in a guild. ❀️\n"
                            if info.get('GuildID') and info.get('GuildID') != "0":
                                guild_info_msg = (f"\n[C][FF00FF]╒═══[b] ⚡︎ Guild Info ⚡︎ [/b]═══╕\n"
                                    f"[FFFFFF]❀️ Guild Name: [00FFFF]{info.get('GuildName', 'N/A')}\n"
                                    f"[FFFFFF]❀️ Guild ID: [00FFFF]{fix_num(info.get('GuildID', 'N/A'))}\n"
                                    f"[FFFFFF]❀️ Guild Level: [00FFFF]{info.get('GuildLevel', 'N/A')}\n"
                                    f"[FFFFFF]❀️ Members: [00FFFF]{info.get('GuildMember', 'N/A')}/{info.get('GuildCapacity', 'N/A')}\n"
                                    f"[C][FF00FF]╘══════════════╛\n")

                            message_info_2 = (f"[C][FFD700]╒═══[b] ⚡︎ Rank Info ⚡︎ [/b]═══╕\n"
                                f"[FFFFFF]❀️ BR Rank: [00FFFF]{fix_num(info.get('BrRankPoint', 'N/A'))}\n"
                                f"[FFFFFF]❀️ CS Rank: [00FFFF]{fix_num(info.get('CsRankPoint', 'N/A'))}\n"
                                f"[C][FFD700]╘═══════════════╛\n{guild_info_msg}\n"
                                f"[FF00FF]❀️ Command Sent By: {sender_name}")
                            clients.send(self.GenResponsMsg(message_info_2))

                        else:
                            error_detail = info_response.get('message', 'An unknown error occurred.')
                            message_info = (f"[C][B][FF0000]═══❌ Info Failed ❌═══\n[FFFFFF]Failed to get player info.\n[FFFF00]Reason: {error_detail}\n[FF0000]══════════════════")
                            clients.send(self.GenResponsMsg(message_info))

                    except Exception as e:
                        print(f"CRITICAL ERROR in /info handler: {e}")
                        clients.send(self.GenResponsMsg("[FF0000][b]An unexpected error occurred processing the /🗿info command."))
####################################
                # GET 100 LIKES COMMAND
                if "1200" in data.hex()[0:4] and b"/like " in data:
                    try:
                        raw_message = data.decode('utf-8', errors='ignore')
                        match = re.search(r'/like\s+(\d+)', raw_message)
                        
                        if not match:
                            clients.send(self.GenResponsMsg("[FF0000]Invalid format. Please use: /🗿like UID"))
                            continue

                        player_id = handle_asterisk_uid(match.group(1))
                        clients.send(self.GenResponsMsg(f"[00FFFF]Connecting to like API for UID: {player_id}... Please wait. ❀️"))
                        
                        likes_info = send_likes(player_id)
                        clients.send(self.GenResponsMsg(likes_info)) 

                    except Exception as e:
                        print(f"Likes Command CRITICAL Error: {e}")
                        clients.send(self.GenResponsMsg("[FF0000][B]A critical error occurred with the /🗿like command."))
                
                # <------- [NEW] /visit COMMAND HANDLER ------->
                if "1200" in data.hex()[0:4] and b"/visit " in data:
                    try:
                        raw_message = data.decode('utf-8', errors='ignore')
                        match = re.search(r'/visit\s+(\d+)', raw_message)
                        
                        if not match:
                            clients.send(self.GenResponsMsg("[FF0000]Invalid format. Please use: /🗿visit UID"))
                            continue
                            
                        player_id = handle_asterisk_uid(match.group(1))
                        clients.send(self.GenResponsMsg(f"[00FFFF]Connecting to visit API for UID: {player_id}... Please wait. ❀️"))
                        
                        visit_info = send_visit(player_id)
                        clients.send(self.GenResponsMsg(visit_info))
                    
                    except Exception as e:
                        print(f"Visit Command CRITICAL Error: {e}")
                        clients.send(self.GenResponsMsg("[FF0000][B]An error occurred with the /🗿visit command."))
                            
                # <------- [NEW] /solo Command Handler ------->
                if "1200" in data.hex()[0:4] and b"/solo" in data:
                    try:
                        leave_packet = self.leave_s()
                        socket_client.send(leave_packet)
                        sleep(1) 
                        
                        solo_packet = self.changes(1) 
                        socket_client.send(solo_packet)
                        
                        clients.send(self.GenResponsMsg("[C][B][00FF00]⚡︎ Switched to Solo mode successfully! ❀️"))
                    except Exception as e:
                        print(f"Error in /solo command: {e}")
                        clients.send(self.GenResponsMsg("[C][B][FF0000]❌ An error occurred in the /🗿solo command."))
                
                # <------- [NEW] /join Command Handler ------->
                if "1200" in data.hex()[0:4] and b"/join " in data:
                    try:
                        raw_message = data.decode('utf-8', errors='ignore')
                        match = re.search(r'/join\s+([a-zA-Z0-9]+)', raw_message)

                        if not match:
                            clients.send(self.GenResponsMsg("[C][B][FF0000]Please provide a team code. Usage: /🗿join [TeamCode]"))
                            continue

                        team_code = match.group(1)
                        
                        leave_packet = self.leave_s()
                        socket_client.send(leave_packet)
                        time.sleep(1) 

                        clients.send(self.GenResponsMsg(f"[C][B][00BFFF]⚡︎ Attempting to join team: {team_code}..."))
                        self.join_by_team_code(socket_client, team_code)
                        clients.send(self.GenResponsMsg(f"[C][B][32CD32]❀️ Successfully joined team lobby! ❀️"))

                    except Exception as e:
                        print(f"CRITICAL ERROR in /join command: {e}. Restarting bot.")
                        clients.send(self.GenResponsMsg("[C][B][FF0000]❌ A critical error occurred. The bot will restart now."))
                        restart_program()

                # <------- [NEW] /go Command Handler ------->
                if "1200" in data.hex()[0:4] and b"/go " in data:
                    try:
                        raw_message = data.decode('utf-8', errors='ignore')
                        match = re.search(r'/go\s+([a-zA-Z0-9]+)', raw_message)

                        if not match:
                            clients.send(self.GenResponsMsg("[C][B][FF0000]Please provide a team code. Usage: /🗿go [TeamCode]"))
                            continue

                        team_code = match.group(1)
                        spam_count = 15 
                        
                        # LEAVE SQUAD BEFORE STARTING
                        leave_packet = self.leave_s()
                        socket_client.send(leave_packet)
                        time.sleep(1)

                        clients.send(self.GenResponsMsg(f"[C][B][FFA500]⚡︎ Joining lobby [FFD700]{team_code}[FFA500] to force start..."))
                        
                        self.join_by_team_code(socket_client, team_code)
                        time.sleep(2) 

                        clients.send(self.GenResponsMsg(f"[C][B][FF0000]⚡︎ Spamming start command {spam_count} times! ⚡︎"))
                        
                        start_packet = self.start_autooo()
                        for _ in range(spam_count):
                            socket_client.send(start_packet)
                            time.sleep(0.1)

                        clients.send(self.GenResponsMsg(f"[C][B][00FF00]❀️ Force start process finished. ❀️"))

                    except Exception as e:
                        print(f"CRITICAL ERROR in /go command: {e}. Restarting bot.")
                        clients.send(self.GenResponsMsg("[C][B][FF0000]❌ A critical error occurred. The bot will restart now."))
                        restart_program()
                
                #<------- [NEW] /lag Command Handler ------->
                if '1200' in data.hex()[0:4] and b'/lag ' in data:
                    try:
                        raw_message = data.decode('utf-8', errors='ignore')
                        match = re.search(r'/laggg\s+([a-zA-Z0-9]+)', raw_message)

                        if not match:
                            clients.send(self.GenResponsMsg("[C][B][FF0000]Please provide a team code. Usage: /🗿lag [TeamCode]"))
                            continue

                        room_id = match.group(1)
                        repeat_count = 2 

                        clients.send(self.GenResponsMsg(f"[C][B][FFA500]⚡︎ Initiating lag process on [FFD700]{room_id}[FFA500]..."))
                        
                        leave_packet = self.leave_s()
                        for i in range(repeat_count):
                            clients.send(self.GenResponsMsg(f"[C][B][FFA500]Running batch {i + 1} of {repeat_count}..."))
                            for _ in range(1111):
                                self.join_by_team_code(socket_client, room_id)
                                time.sleep(0.001) 
                                socket_client.send(leave_packet)
                                time.sleep(0.001)
                        
                        clients.send(self.GenResponsMsg(f"[C][B][00FF00]❀️ Lag process finished on [FFD700]{room_id}! ❀️"))

                    except Exception as e:
                        print(f"CRITICAL ERROR in /laggg command: {e}. Restarting bot.")
                        clients.send(self.GenResponsMsg("[C][B][FF0000]❌ A critical error occurred. The bot will restart now."))
                        restart_program()

####################################
                if "1200" in data.hex()[0:4] and b"/help" in data:
                    help_part_1 = f"""[C][B][FFD700]═══⚡︎ GOD JEXAR'S BOT | HELP 1/3 ⚡︎═══
[FFFFFF]❀️ Open Team for a Friend:
[00FFFF]/🗿snd [UID]

[FFFFFF]❀️ Change Team Size:
[00FFFF]/🗿3s, /🗿4s, /🗿5s, /🗿6s

[FFFFFF]❀️ Invite Player to Team:
[00FFFF]/🗿inv [UID]

[FFFFFF]❀️ Spam Join Requests:
[00FFFF]/🗿sm [UID]

[FFFFFF]❀️ Join Team via Code:
[00FFFF]/🗿join [TeamCode]
[FFD700]══════════════════════"""
                    clients.send(self.GenResponsMsg(help_part_1))
                    time.sleep(1)

                    help_part_2 = f"""[C][B][FFD700]═══⚡︎ GOD JEXAR'S BOT | HELP 2/3 ⚡︎═══
[FFFFFF]❀️ Spam in Room Chat:
[00FFFF]/🗿room [UID]

[FFFFFF]❀️ Lag the group :
[00FFFF]/🗿lag [TEAM CODE]

[FFFFFF]❀️ Get Full Player Info:
[00FFFF]/🗿info [UID]

[FFFFFF]❀️ Get Player Status (Online/etc):
[00FFFF]/🗿status [UID]

[FFFFFF]❀️ Check if Player is Banned:
[00FFFF]/🗿check [UID]

[FFFFFF]❀️ Spam Friend Requests:
[00FFFF]/🗿spm [UID]

[FFFFFF]❀️ Check Player's Region:
[00FFFF]/🗿region [UID]
[FFD700]══════════════════════"""
                    clients.send(self.GenResponsMsg(help_part_2))
                    time.sleep(1)
                    
                    help_part_3 = f"""[C][B][FFD700]═══⚡︎ GOD JEXAR'S BOT | HELP 3/3 ⚡︎═══
[FFFFFF]❀️ Add 100 Likes to Account:
[00FFFF]/🗿like [UID]

[FFFFFF]❀️ Send 1000 Visits to Account:
[00FFFF]/🗿visit [UID]

[FFFFFF]❀️ Force Start a Match:
[00FFFF]/🗿go [TeamCode]

[FFFFFF]❀️ Leave Squad & Go Solo:
[00FFFF]/🗿solo

[FFFFFF]❀️ Chat with AI (ChatGPT):
[00FFFF]/🗿ai [your question]

[C][B][FF00FF]❀️ OWNER: @GODJEXAR ❀️
[FFD700]══════════════════════"""
                    clients.send(self.GenResponsMsg(help_part_3))
        
        except (socket.error, BrokenPipeError, ConnectionResetError) as e:
            print(f"Socket error occurred: {e}")
        except Exception as e:
            print(f"A critical unhandled error occurred in the main loop: {e}")
        finally:
            print("Restarting due to an error or connection loss.")
            restart_program()


#━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    
    def  parse_my_message(self, serialized_data):
        MajorLogRes = MajorLoginRes_pb2.MajorLoginRes()
        MajorLogRes.ParseFromString(serialized_data)
        
        timestamp = MajorLogRes.kts
        key = MajorLogRes.ak
        iv = MajorLogRes.aiv
        BASE64_TOKEN = MajorLogRes.token
        timestamp_obj = Timestamp()
        timestamp_obj.FromNanoseconds(timestamp)
        timestamp_seconds = timestamp_obj.seconds
        timestamp_nanos = timestamp_obj.nanos
        combined_timestamp = timestamp_seconds * 1_000_000_000 + timestamp_nanos
        return combined_timestamp, key, iv, BASE64_TOKEN

    def GET_PAYLOAD_BY_DATA(self,JWT_TOKEN , NEW_ACCESS_TOKEN,date):
        token_payload_base64 = JWT_TOKEN.split('.')[1]
        token_payload_base64 += '=' * ((4 - len(token_payload_base64) % 4) % 4)
        decoded_payload = base64.urlsafe_b64decode(token_payload_base64).decode('utf-8')
        decoded_payload = json.loads(decoded_payload)
        NEW_EXTERNAL_ID = decoded_payload['external_id']
        SIGNATURE_MD5 = decoded_payload['signature_md5']
        now = datetime.now()
        now =str(now)[:len(str(now))-7]
        formatted_time = date
        payload = bytes.fromhex("3a07312e3131342e32aa01026172b201203535656437353966636639346638353831336535376232656338343932663563ba010134ea0140366662376664656638363538666430333137346564353531653832623731623231646238313837666130363132633865616631623633616136383766316561659a060134a2060134ca03203734323862323533646566633136343031386336303461316562626665626466")
        payload = payload.replace(b"2024-12-26 13:02:43", str(now).encode())
        payload = payload.replace(b"88332848f415ca9ca98312edcd5fe8bc6547bc6d0477010a7feaf97e3435aa7f", NEW_ACCESS_TOKEN.encode("UTF-8"))
        payload = payload.replace(b"e1ccc10e70d823f950f9f4c337d7d20a", NEW_EXTERNAL_ID.encode("UTF-8"))
        payload = payload.replace(b"7428b253defc164018c604a1ebbfeMEf", SIGNATURE_MD5.encode("UTF-8"))
        PAYLOAD = payload.hex()
        PAYLOAD = encrypt_api(PAYLOAD)
        PAYLOAD = bytes.fromhex(PAYLOAD)
        ip,port = self.GET_LOGIN_DATA(JWT_TOKEN , PAYLOAD)
        return ip,port
    
    def dec_to_hex(ask):
        ask_result = hex(ask)
        final_result = str(ask_result)[2:]
        if len(final_result) == 1:
            final_result = "0" + final_result
            return final_result
        else:
            return final_result
    def convert_to_hex(PAYLOAD):
        hex_payload = ''.join([f'{byte:02x}' for byte in PAYLOAD])
        return hex_payload
    def convert_to_bytes(PAYLOAD):
        payload = bytes.fromhex(PAYLOAD)
        return payload
    def GET_LOGIN_DATA(self, JWT_TOKEN, PAYLOAD):
        url = "https://clientbp.common.ggbluefox.com/GetLoginData"
        headers = {
            'Expect': '100-continue',
            'Authorization': f'Bearer {JWT_TOKEN}',
            'X-Unity-Version': '2018.4.11f1',
            'X-GA': 'v1 1',
            'ReleaseVersion': freefire_version,
            'Content-Type': 'application/x-www-form-urlencoded',
            'User-Agent': 'Dalvik/2.1.0 (Linux; U; Android 9; G011A Build/PI)',
            'Host': 'clientbp.common.ggbluefox.com',
            'Connection': 'close',
            'Accept-Encoding': 'gzip, deflate, br',
        }
        
        max_retries = 3
        attempt = 0

        while attempt < max_retries:
            try:
                response = requests.post(url, headers=headers, data=PAYLOAD,verify=False)
                response.raise_for_status()
                x = response.content.hex()
                json_result = get_available_room(x)
                parsed_data = json.loads(json_result)
                print(parsed_data)
                address = parsed_data['32']['data']
                ip = address[:len(address) - 6]
                port = address[len(address) - 5:]
                return ip, port
            
            except requests.RequestException as e:
                print(f"Request failed: {e}. Attempt {attempt + 1} of {max_retries}. Retrying...")
                attempt += 1
                time.sleep(2)

        print("Failed to get login data after multiple attempts.")
        return None, None

    def guest_token(self,uid , password):
        url = "https://100067.connect.garena.com/oauth/guest/token/grant"
        headers = {"Host": "100067.connect.garena.com","User-Agent": "GarenaMSDK/4.0.19P4(G011A ;Android 11;en;BD;)","Content-Type": "application/x-www-form-urlencoded","Accept-Encoding": "gzip, deflate, br","Connection": "close",}
        data = {"uid": f"{uid}","password": f"{password}","response_type": "token","client_type": "2","client_secret": client_secret,"client_id": "100067",}
        response = requests.post(url, headers=headers, data=data)
        data = response.json()
        NEW_ACCESS_TOKEN = data['access_token']
        NEW_OPEN_ID = data['open_id']
        OLD_ACCESS_TOKEN = "6fb7fdef8658fd03174ed551e82b71b21db8187fa0612c8eaf1b63aa687f1eae"
        OLD_OPEN_ID = "55ed759fcf94f85813e57b2ec8492f5c"
        time.sleep(0.2)
        data = self.TOKEN_MAKER(OLD_ACCESS_TOKEN , NEW_ACCESS_TOKEN , OLD_OPEN_ID , NEW_OPEN_ID,uid)
        return(data)
        
    def TOKEN_MAKER(self,OLD_ACCESS_TOKEN , NEW_ACCESS_TOKEN , OLD_OPEN_ID , NEW_OPEN_ID,id):
        headers = {
            'X-Unity-Version': '2018.4.11f1',
            'ReleaseVersion': 'OB50',
            'Content-Type': 'application/x-www-form-urlencoded',
            'X-GA': 'v1 1',
            'Content-Length': '928',
            'User-Agent': 'Dalvik/2.1.0 (Linux; U; Android 7.1.2; ASUS_Z01QD Build/QKQ1.190825.002)',
            'Host': 'loginbp.common.ggbluefox.com',
            'Connection': 'Keep-Alive',
            'Accept-Encoding': 'gzip'
        }
        data = bytes.fromhex(paylod_token1)
        data = data.replace(OLD_OPEN_ID.encode(),NEW_OPEN_ID.encode())
        data = data.replace(OLD_ACCESS_TOKEN.encode() , NEW_ACCESS_TOKEN.encode())
        hex = data.hex()
        d = encrypt_api(data.hex())
        Final_Payload = bytes.fromhex(d)
        URL = "https://loginbp.ggblueshark.com/MajorLogin"

        RESPONSE = requests.post(URL, headers=headers, data=Final_Payload,verify=False)
        
        combined_timestamp, key, iv, BASE64_TOKEN = self.parse_my_message(RESPONSE.content)
        if RESPONSE.status_code == 200:
            if len(RESPONSE.text) < 10:
                return False
            ip,port =self.GET_PAYLOAD_BY_DATA(BASE64_TOKEN,NEW_ACCESS_TOKEN,1)
            self.key = key
            self.iv = iv
            print(key, iv)
            return(BASE64_TOKEN,key,iv,combined_timestamp,ip,port)
        else:
            return False
    
    def time_to_seconds(hours, minutes, seconds):
        return (hours * 3600) + (minutes * 60) + seconds

    def seconds_to_hex(seconds):
        return format(seconds, '04x')
    
    def extract_time_from_timestamp(timestamp):
        dt = datetime.fromtimestamp(timestamp)
        h = dt.hour
        m = dt.minute
        s = dt.second
        return h, m, s
    
    def get_tok(self):
        global g_token
        token, key, iv, Timestamp, ip, port = self.guest_token(self.id, self.password)
        g_token = token
        print(ip, port)
        try:
            decoded = jwt.decode(token, options={"verify_signature": False})
            account_id = decoded.get('account_id')
            encoded_acc = hex(account_id)[2:]
            hex_value = dec_to_hex(Timestamp)
            time_hex = hex_value
            BASE64_TOKEN_ = token.encode().hex()
            print(f"Token decoded and processed. Account ID: {account_id}")
        except Exception as e:
            print(f"Error processing token: {e}")
            return

        try:
            encrypted_token_hex = encrypt_packet(BASE64_TOKEN_, key, iv)
            head = self._build_final_packet(f"0115{encoded_acc}{time_hex}", "")[:-1] # Create base header
            head_len_hex = hex(len(encrypted_token_hex) // 2)[2:]
            
            zeros_map = {9: '0000000', 8: '00000000', 10: '000000', 7: '000000000'}
            zeros = zeros_map.get(len(encoded_acc), '00000000')
            
            final_head = f'0115{zeros}{encoded_acc}{time_hex}00000{head_len_hex}'
            final_token = final_head + encrypted_token_hex
            print("Final token constructed successfully.")
        except Exception as e:
            print(f"Error constructing final token: {e}")
            return
        
        self.connect(final_token, ip, port, 'anything', key, iv)
        return final_token, key, iv

def scheduled_restart():
    """Waits for 10 minutes and then calls the restart function."""
    restart_delay = 600  # 10 minutes
    print(f"Bot is running. Scheduled restart in {restart_delay / 60} minutes.")
    time.sleep(restart_delay)
    print("Scheduled restart initiated...")
    restart_program()

if __name__ == "__main__":
    try:
        # Start the scheduled restart timer in a separate thread
        restart_thread = threading.Thread(target=scheduled_restart, daemon=True)
        restart_thread.start()

        with open('accs.txt', 'r') as file:
            data = json.load(file)
        ids_passwords = list(data.items())
        def run_client(id, password):
            print(f"ID: {id}, Password: {password}")
            client = FF_CLIENT(id, password)
        
        max_range = 300000
        num_clients = len(ids_passwords)
        num_threads = 1
        start = 0
        end = max_range
        step = (end - start) // num_threads
        threads = []
        for i in range(num_threads):
            ids_for_thread = ids_passwords[i % num_clients]
            id, password = ids_for_thread
            thread = threading.Thread(target=run_client, args=(id, password))
            threads.append(thread)
            time.sleep(3)
            thread.start()

        for thread in threads:
            thread.join()
            
    except Exception as e:
        logging.basicConfig(level=logging.ERROR)
        logging.error(f"A critical error occurred during startup: {e}")
        print("Restarting the script due to a startup error...")
        restart_program()