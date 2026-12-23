import streamlit as st
import pandas as pd
import base64, os, io

# THE BIBLICAL REGISTRY: Explicitly includes all 23 territory nomenclature tokens
CORE_TOKENS = [
    "us", "fr", "uk", "it", "de", "sp", "br", "mx", "can", "in", "jp", 
    "sk", "den", "swe", "nor", "fin", "sv", "sle", "cro", "bg", "ro", "mol", "cr"
]

# Instant Memory Cache Bootstrapper: Reads the filesystem once and retains data permanently in RAM
if "text_memory_cache" not in st.session_state:
    st.session_state.text_memory_cache = {}
    for token in CORE_TOKENS:
        for prefix in ["methodology", "sources"]:
            # Hardcoded Mexico override removed entirely so it naturally looks for sources_mx.txt
            filename = f"{prefix}_{token}.txt"
                
            content = ""
            if os.path.exists(filename):
                try:
                    with open(filename, "r", encoding="utf-8") as f:
                        content = str(f.read().strip())
                except Exception:
                    content = ""
            st.session_state.text_memory_cache[filename] = content

def load_text_asset(filename, default_text=""):
    return st.session_state.text_memory_cache.get(filename, default_text)

st.set_page_config(page_title="ESHAP CSAI Dashboard", layout="wide")
# ==============================================================================
# CANONICAL REVISED BASE DATA LEDGERS (DEPLOYMENT BLOCK 1 OF 3)
# Format: [Platform, All P13+, 55+ Layer, 13-54 Workfc, 13-44 Youth, 13-34 Core, 13-24 Gen Z]
# ==============================================================================

US_BASE = [
    ["YOUTUBE", 2258.4, 648.6, 1609.8, 1219.9, 916.2, 540.3],
    ["INSTAGRAM", 1590.5, 424.9, 1165.6, 976.7, 756.3, 456.8],
    ["FACEBOOK", 1484.4, 650.5, 833.9, 535.1, 297.1, 122.4],
    ["DISNEY", 1402.0, 569.5, 832.5, 608.5, 403.5, 198.2],
    ["NBCU", 1326.1, 646.0, 680.1, 476.6, 299.1, 134.8],
    ["TIKTOK", 1160.3, 141.9, 1018.4, 832.7, 658.2, 439.2],
    ["NETFLIX", 1128.4, 291.6, 836.8, 637.1, 419.8, 210.8],
    ["FOX", 1098.2, 581.5, 516.7, 344.2, 206.3, 86.2],
    ["PARAMOUNT", 1037.4, 541.9, 495.5, 342.4, 210.7, 93.8],
    ["WBD", 789.8, 396.4, 393.4, 272.2, 166.9, 73.1],
    ["AMAZON", 569.5, 191.5, 378.0, 290.8, 189.2, 85.4]
]

FR_BASE = [
    ["FACEBOOK", 509.1, 260.4, 248.7, 152.9, 77.7, 29.8],
    ["FRANCE TV", 464.3, 307.9, 156.4, 113.1, 76.7, 41.3],
    ["INSTAGRAM", 408.8, 112.1, 296.7, 249.4, 195.8, 117.7],
    ["TF1", 390.5, 193.0, 197.5, 149.3, 104.3, 52.3],
    ["YOUTUBE", 358.1, 113.7, 244.4, 185.1, 138.6, 81.4],
    ["NETFLIX", 329.8, 61.9, 267.9, 216.7, 144.0, 72.1],
    ["TIKTOK", 268.2, 22.9, 245.3, 199.7, 158.1, 106.5],
    ["GROUP M6", 248.6, 121.0, 127.6, 97.7, 67.2, 31.0],
    ["CANAL+ GROUP", 184.5, 92.8, 91.7, 66.8, 45.3, 18.1],
    ["DISNEY", 142.3, 35.1, 107.2, 83.2, 54.4, 24.4],
    ["AMAZON", 121.0, 36.1, 84.9, 68.4, 44.3, 19.8],
    ["WBD", 118.2, 54.0, 64.2, 47.7, 31.1, 13.7],
    ["ARTE", 93.4, 42.1, 51.3, 39.2, 27.1, 10.6],
    ["L'ÉQUIPE", 52.1, 16.5, 35.6, 26.7, 17.8, 7.8],
    ["DAZN", 21.1, 3.8, 17.3, 14.8, 11.4, 6.4]
]

DE_BASE = [
    ["FACEBOOK", 528.8, 307.9, 220.9, 132.4, 65.1, 23.8],
    ["ARD", 489.6, 353.0, 136.6, 87.9, 51.3, 22.7],
    ["ZDF", 459.4, 329.5, 129.9, 85.4, 51.3, 21.9],
    ["RTL GROUP", 442.8, 245.2, 197.6, 147.8, 104.3, 48.2],
    ["YOUTUBE", 435.5, 159.1, 276.4, 206.1, 152.4, 88.2],
    ["INSTAGRAM", 412.4, 132.8, 279.6, 237.4, 186.1, 107.4],
    ["NETFLIX", 386.2, 74.1, 312.1, 248.4, 158.3, 79.4],
    ["PROSIEBENSAT.1", 315.4, 167.2, 148.2, 109.7, 74.5, 33.0],
    ["TIKTOK", 312.7, 27.8, 284.9, 231.0, 176.8, 118.7],
    ["AMAZON", 205.6, 58.3, 147.3, 119.5, 76.2, 33.1],
    ["DISNEY", 168.4, 37.9, 130.5, 101.2, 65.5, 28.4],
    ["WBD", 118.2, 56.4, 61.8, 45.8, 29.3, 12.6]
]

UK_BASE = [
    ["BBC", 679.2, 455.3, 223.9, 154.9, 106.5, 55.2],
    ["FACEBOOK", 521.4, 281.6, 239.8, 146.9, 73.9, 28.0],
    ["YOUTUBE", 468.5, 136.3, 332.2, 248.9, 187.4, 110.2],
    ["ITV", 436.8, 255.1, 181.7, 127.6, 84.4, 41.8],
    ["TIKTOK", 482.5, 41.3, 441.2, 357.8, 285.9, 195.8],
    ["INSTAGRAM", 425.6, 122.4, 303.2, 257.6, 202.8, 117.3],
    ["NETFLIX", 408.3, 76.4, 331.9, 261.2, 168.9, 84.8],
    ["SKY GROUP", 332.1, 167.9, 164.2, 115.6, 70.9, 30.8],
    ["CHANNEL 4", 279.5, 156.4, 123.1, 82.8, 51.3, 21.6],
    ["DISNEY", 204.6, 46.8, 157.8, 122.3, 79.1, 34.4],
    ["PARAMOUNT", 198.4, 114.2, 84.2, 59.1, 36.2, 15.6],
    ["WBD", 181.2, 95.8, 85.4, 59.9, 32.8, 14.3],
    ["AMAZON", 176.9, 53.1, 123.8, 100.4, 63.8, 27.8]
]

IT_BASE = [
    ["Rai", 468.2, 344.5, 123.7, 94.6, 67.3, 40.9],
    ["FACEBOOK", 442.5, 251.8, 190.7, 116.4, 57.8, 21.5],
    ["MFE (Mediaset)", 378.4, 215.2, 163.2, 123.5, 88.4, 45.2],
    ["YOUTUBE", 342.6, 112.4, 230.2, 171.8, 129.6, 76.2],
    ["INSTAGRAM", 331.9, 98.6, 233.3, 198.4, 156.2, 89.8],
    ["NETFLIX", 278.5, 56.4, 222.1, 173.8, 112.4, 56.8],
    ["TIKTOK", 264.1, 21.8, 242.3, 196.4, 156.8, 107.2],
    ["SKY ITALIA", 156.8, 84.2, 72.6, 51.4, 31.6, 13.8],
    ["DISNEY", 148.2, 34.1, 114.1, 88.4, 57.1, 24.8],
    ["WBD", 141.5, 72.8, 68.7, 49.2, 31.4, 13.5],
    ["AMAZON", 127.3, 37.9, 89.4, 72.6, 46.1, 20.1]
]

ES_BASE = [
    ["FACEBOOK", 358.4, 194.2, 164.2, 100.8, 50.4, 18.9],
    ["ATRESMEDIA", 334.6, 186.5, 148.1, 112.4, 80.6, 41.2],
    ["RTVE (Radiotelevisión Española)", 328.9, 225.4, 103.5, 79.8, 57.2, 35.4],
    ["INSTAGRAM", 312.5, 88.4, 224.1, 190.8, 150.4, 86.8],
    ["MEDIASET ESPAÑA", 291.4, 162.8, 128.6, 97.5, 69.8, 35.6],
    ["YOUTUBE", 289.2, 86.5, 202.7, 151.4, 114.2, 67.4],
    ["TIKTOK", 268.5, 19.4, 249.1, 201.8, 161.2, 110.4],
    ["NETFLIX", 224.8, 44.2, 180.6, 141.2, 91.4, 46.2],
    ["MOVISTAR+ (Telefónica)", 128.4, 67.5, 60.9, 43.4, 26.8, 11.8],
    ["DISNEY", 104.2, 22.8, 81.4, 63.1, 40.8, 17.6],
    ["WBD (MAX)", 92.6, 44.8, 47.8, 35.4, 22.8, 9.9],
    ["AMAZON", 86.5, 25.1, 61.4, 49.8, 31.6, 13.8]
]

MX_BASE = [
    ["TELEVISAUNIVISION", 1328.4, 456.2, 872.2, 684.5, 508.4, 261.2],
    ["FACEBOOK", 1184.6, 368.5, 816.1, 524.8, 286.4, 112.8],
    ["INSTAGRAM", 1042.5, 178.4, 864.1, 748.2, 612.4, 368.5],
    ["YOUTUBE", 986.2, 134.8, 851.4, 638.5, 498.2, 308.4],
    ["TIKTOK", 974.8, 42.6, 932.2, 768.4, 628.5, 456.2],
    ["NETFLIX", 524.6, 52.8, 471.8, 372.4, 248.6, 128.4],
    ["TV AZTECA", 412.8, 184.6, 228.2, 172.4, 118.5, 52.4],
    ["AMAZON", 218.4, 29.5, 188.9, 154.8, 102.4, 46.2],
    ["DISNEY", 196.2, 24.8, 171.4, 135.2, 89.6, 41.4],
    ["WBD (MAX)", 172.5, 36.4, 136.1, 102.4, 66.2, 30.8],
    ["IMAGEN TELEVISIÓN", 159.0, 108.4, 50.6, 33.4, 19.2, 8.6]
]

BR_BASE = [
    ["GRUPO GLOBO", 2248.6, 846.2, 1402.4, 1084.2, 796.5, 412.8],
    ["YOUTUBE", 1564.2, 268.4, 1295.8, 964.2, 748.5, 458.2],
    ["INSTAGRAM", 1512.8, 294.5, 1218.3, 1054.2, 864.5, 512.4],
    ["FACEBOOK", 1386.4, 486.2, 900.2, 578.4, 314.8, 122.6],
    ["TIKTOK", 1184.5, 64.2, 1120.3, 918.4, 748.6, 542.8],
    ["NETFLIX", 784.2, 108.4, 675.8, 528.4, 352.6, 184.2],
    ["RECORD GROUP", 548.6, 286.4, 262.2, 194.5, 128.4, 58.6],
    ["SBT (Sist. Brasileiro de Televisão)", 462.4, 234.8, 227.6, 171.4, 116.8, 54.2],
    ["AMAZON", 342.8, 58.4, 284.4, 232.6, 152.4, 68.8],
    ["DISNEY", 286.4, 44.2, 242.2, 188.4, 124.2, 56.8],
    ["WBD (MAX)", 254.2, 68.4, 185.8, 136.8, 86.4, 39.2],
    ["BAND (Grupo Bandeirantes)", 184.9, 98.6, 86.3, 61.2, 38.8, 15.8]
]

# ==============================================================================
# CANONICAL REVISED BASE DATA LEDGERS (DEPLOYMENT BLOCK 2 OF 3)
# Format: [Platform, All P13+, 55+ Layer, 13-54 Workfc, 13-44 Youth, 13-34 Core, 13-24 Gen Z]
# ==============================================================================

BG_BASE = [
    ["META", 614.8, 226.4, 388.4, 294.2, 206.8, 108.4],
    ["YOUTUBE", 412.6, 98.4, 314.2, 248.6, 192.4, 118.2],
    ["NOVA BROADCASTING", 348.2, 168.4, 179.8, 118.2, 74.6, 34.8],
    ["bTV MEDIA GROUP (W/ VOYO)", 324.5, 152.6, 171.9, 114.8, 73.2, 34.2],
    ["TIKTOK", 296.4, 18.2, 278.2, 226.4, 182.8, 126.5],
    ["BNT (Bulgarian Nat. TV)", 268.4, 164.2, 104.2, 66.8, 41.4, 19.6],
    ["NETFLIX", 214.8, 28.4, 186.4, 148.2, 102.4, 51.8],
    ["AMAZON", 132.4, 18.6, 113.8, 89.6, 63.8, 33.4],
    ["DISNEY", 78.2, 11.4, 66.8, 51.8, 36.4, 18.8],
    ["WBD", 58.7, 9.2, 49.5, 38.6, 26.8, 13.8]
]

CA_BASE = [
    ["YOUTUBE", 1184.6, 312.4, 872.2, 648.5, 482.4, 268.5],
    ["BELL MEDIA (CTV)", 1042.5, 486.2, 556.3, 378.4, 248.6, 132.4],
    ["INSTAGRAM", 946.8, 218.4, 728.4, 594.2, 468.5, 264.2],
    ["NETFLIX", 842.6, 184.2, 658.4, 542.6, 376.4, 198.2],
    ["TIKTOK", 786.4, 64.2, 722.2, 588.4, 464.2, 328.4],
    ["CBC (Radio-Canada)", 724.8, 396.4, 328.4, 208.6, 132.4, 74.2],
    ["FACEBOOK", 684.2, 318.4, 365.8, 234.6, 134.8, 54.2],
    ["ROGERS (Sportsnet)", 612.4, 284.6, 327.8, 212.4, 132.6, 76.4],
    ["AMAZON", 486.2, 108.4, 377.8, 294.6, 206.4, 108.6],
    ["DISNEY", 328.4, 62.4, 266.0, 206.4, 144.2, 74.8],
    ["CORUS (Global TV)", 318.6, 168.4, 150.2, 102.4, 64.2, 35.4],
    ["WBD (MAX)", 242.5, 52.8, 189.7, 144.8, 98.6, 52.4]
]

CRO_BASE = [
    ["META", 364.8, 138.4, 226.4, 174.2, 124.8, 66.4],
    ["NOVA TV CROATIA", 238.4, 118.2, 120.2, 78.4, 48.2, 22.8],
    ["RTL HRVATSKA (W/ VOYO)", 218.6, 102.4, 116.2, 78.6, 49.4, 24.2],
    ["YOUTUBE", 214.2, 56.8, 157.4, 121.8, 92.6, 56.4],
    ["HRT (Hrvatska radiotelevizija)", 208.4, 124.6, 83.8, 53.2, 32.4, 15.2],
    ["TIKTOK", 152.6, 9.8, 142.8, 114.6, 90.8, 62.4],
    ["NETFLIX", 136.4, 21.8, 114.6, 90.4, 62.8, 31.2],
    ["AMAZON", 82.6, 12.4, 70.2, 55.4, 38.8, 20.4],
    ["DISNEY", 48.2, 7.2, 41.0, 31.8, 21.8, 11.4],
    ["WBD", 36.8, 5.6, 31.2, 24.6, 16.8, 8.8]
]

CR_BASE = [
    ["META", 684.2, 268.4, 415.8, 318.4, 224.6, 114.8],
    ["TV NOVA / ONEPLAY", 468.4, 234.6, 233.8, 158.4, 98.6, 46.8],
    ["ČT (Česká televize)", 442.6, 264.8, 177.8, 112.4, 68.2, 31.8],
    ["YOUTUBE", 386.4, 108.4, 278.0, 198.4, 142.6, 74.8],
    ["PRIMA GROUP", 312.8, 178.4, 134.4, 84.2, 49.6, 23.4],
    ["NETFLIX", 248.6, 42.4, 206.2, 156.4, 104.8, 50.2],
    ["TIKTOK", 218.4, 14.6, 203.8, 154.2, 118.4, 81.2],
    ["AMAZON", 154.2, 28.4, 125.8, 96.4, 67.8, 34.8],
    ["DISNEY", 94.8, 16.8, 78.0, 59.4, 40.2, 21.2],
    ["WBD (MAX)", 72.6, 12.8, 59.8, 45.6, 30.8, 16.2]
]

DEN_BASE = [
    ["META", 384.6, 154.2, 230.4, 176.8, 126.4, 64.2],
    ["TV2 DANMARK", 238.4, 118.6, 119.8, 78.4, 49.2, 23.8],
    ["DR (Danmarks Radio)", 212.6, 122.4, 90.2, 55.8, 33.6, 16.2],
    ["YOUTUBE", 196.4, 52.8, 143.6, 102.4, 74.8, 38.4],
    ["NETFLIX", 168.2, 31.4, 136.8, 106.4, 73.2, 35.8],
    ["TIKTOK", 132.4, 8.6, 123.8, 94.8, 73.6, 51.4],
    ["AMAZON", 104.8, 21.2, 83.6, 64.8, 46.4, 24.6],
    ["VIAPLAY GROUP", 72.4, 22.8, 49.6, 36.2, 23.4, 11.2],
    ["DISNEY", 64.2, 12.6, 51.6, 38.4, 27.6, 13.8],
    ["WBD", 49.0, 9.8, 39.2, 29.6, 20.2, 10.8]
]

FIN_BASE = [
    ["YLE (Yleisradio)", 260.0, 135.0, 125.0, 76.0, 46.0, 22.0],
    ["MTV3 (Telia Company)", 217.0, 97.0, 120.0, 78.0, 52.0, 24.0],
    ["META", 210.0, 38.0, 172.0, 138.0, 102.0, 52.0],
    ["YOUTUBE", 180.0, 45.0, 135.0, 95.0, 70.0, 36.0],
    ["NETFLIX", 139.0, 24.0, 115.0, 90.0, 62.0, 32.0],
    ["TIKTOK", 113.0, 3.0, 110.0, 85.0, 66.0, 48.0],
    ["SANOMA (Nelonen)", 103.0, 55.0, 48.0, 30.0, 18.0, 8.0],
    ["AMAZON", 95.0, 16.0, 79.0, 62.0, 44.0, 24.0],
    ["DISNEY", 57.0, 9.0, 48.0, 36.0, 25.0, 13.0],
    ["WBD", 42.0, 7.0, 35.0, 27.0, 19.0, 10.0]
]

IN_BASE = [
    ["META", 4684.2, 642.8, 4041.4, 3384.6, 2642.8, 1568.4],
    ["YOUTUBE", 3428.6, 486.4, 2942.2, 2512.4, 1984.6, 1186.2],
    ["JIOSTAR (Star TV)", 3184.5, 768.4, 2416.1, 1924.8, 1418.6, 768.4],
    ["TIKTOK", 2142.8, 112.4, 2030.4, 1768.2, 1442.6, 924.8],
    ["NETFLIX", 942.6, 98.4, 844.2, 684.6, 462.4, 186.2],
    ["ZEE ENTERTAINMENT", 748.4, 312.6, 435.8, 254.2, 152.4, 71.8],
    ["AMAZON", 648.2, 68.4, 579.8, 468.2, 332.4, 148.6],
    ["SONY PICTURES NET.", 564.8, 238.4, 326.4, 196.2, 116.4, 54.8],
    ["DOORDARSHAN", 486.2, 318.4, 167.8, 98.4, 56.8, 23.4],
    ["SUN TV NETWORK", 461.7, 214.2, 247.5, 151.2, 93.4, 41.8]
]

JP_BASE = [
    ["YOUTUBE", 1486.4, 564.2, 922.2, 624.8, 442.6, 248.4],
    ["NHK", 1184.2, 742.6, 441.6, 268.4, 158.2, 81.4],
    ["META", 942.8, 412.6, 530.2, 368.4, 246.8, 124.2],
    ["TVER (Commercial)", 768.4, 218.4, 550.0, 412.6, 302.4, 158.6],
    ["NIPPON TV", 742.6, 448.2, 294.4, 182.4, 106.4, 53.2],
    ["FUJI MEDIA", 664.8, 412.4, 252.4, 158.6, 93.8, 45.2],
    ["NETFLIX", 618.4, 148.6, 469.8, 346.2, 224.8, 104.2],
    ["TBS HOLDINGS", 604.2, 378.4, 225.8, 136.4, 80.6, 36.8],
    ["TV ASAHI", 542.6, 342.8, 199.8, 116.4, 70.8, 33.4],
    ["TIKTOK", 528.4, 58.6, 469.8, 334.2, 238.6, 152.4],
    ["AMAZON", 512.8, 124.2, 388.6, 294.8, 202.4, 98.6],
    ["ABEMA", 408.6, 68.4, 340.2, 258.4, 186.8, 108.4],
    ["U-NEXT", 254.2, 68.2, 186.0, 134.2, 91.2, 43.8],
    ["DISNEY", 188.4, 42.6, 145.8, 109.8, 74.6, 39.2],
    ["WBD", 153.8, 34.2, 119.6, 92.4, 61.4, 30.8]
]

# ==============================================================================
# CANONICAL REVISED BASE DATA LEDGERS (DEPLOYMENT BLOCK 3 OF 3)
# Format: [Platform, All P13+, 55+ Layer, 13-54 Workfc, 13-44 Youth, 13-34 Core, 13-24 Gen Z]
# ==============================================================================

MOL_BASE = [
    ["YOUTUBE",                        151.0,   16.0,  135.0,  110.0,   88.0,   56.0],
    ["META",                           135.0,   22.0,  113.0,   92.0,   72.0,   38.0],
    ["TIKTOK",                         116.0,    1.0,  115.0,   95.0,   78.0,   58.0],
    ["M1 (Moldova 1)",                 112.0,   38.0,   74.0,   48.0,   31.0,   16.0],
    ["NETFLIX",                         81.0,    5.0,   76.0,   62.0,   44.0,   22.0],
    ["PRO TV MOLDOVA (W/ LEAKED VOYO)", 77.0,  24.0,   53.0,   36.0,   24.0,   11.0],
    ["JURNAL TV",                       71.0,   24.0,   47.0,   30.0,   19.0,   10.0],
    ["AMAZON",                          56.0,    4.0,   52.0,   41.0,   29.0,   15.0],
    ["DISNEY",                          30.0,    2.0,   28.0,   22.0,   16.0,    8.0],
MOL_BASE = [
    ["YOUTUBE",                        151.0,   16.0,  135.0,  110.0,   88.0,   56.0],
    ["META",                           135.0,   22.0,  113.0,   92.0,   72.0,   38.0],
    ["TIKTOK",                         116.0,    1.0,  115.0,   95.0,   78.0,   58.0],
    ["M1 (Moldova 1)",                 112.0,   38.0,   74.0,   48.0,   31.0,   16.0],
    ["NETFLIX",                         81.0,    5.0,   76.0,   62.0,   44.0,   22.0],
    ["PRO TV MOLDOVA (W/ LEAKED VOYO)", 77.0,  24.0,   53.0,   36.0,   24.0,   11.0],
    ["JURNAL TV",                       71.0,   24.0,   47.0,   30.0,   19.0,   10.0],
    ["AMAZON",                          56.0,    4.0,   52.0,   41.0,   29.0,   15.0],
    ["DISNEY",                          30.0,    2.0,   28.0,   22.0,   16.0,    8.0],
MOL_BASE = [
    ["YOUTUBE",                        151.0,   16.0,  135.0,  110.0,   88.0,   56.0],
    ["META",                           135.0,   22.0,  113.0,   92.0,   72.0,   38.0],
    ["TIKTOK",                         116.0,    1.0,  115.0,   95.0,   78.0,   58.0],
    ["M1 (Moldova 1)",                 112.0,   38.0,   74.0,   48.0,   31.0,   16.0],
    ["NETFLIX",                         81.0,    5.0,   76.0,   62.0,   44.0,   22.0],
    ["PRO TV MOLDOVA (W/ LEAKED VOYO)", 77.0,  24.0,   53.0,   36.0,   24.0,   11.0],
    ["JURNAL TV",                       71.0,   24.0,   47.0,   30.0,   19.0,   10.0],
    ["AMAZON",                          56.0,    4.0,   52.0,   41.0,   29.0,   15.0],
    ["DISNEY",                          30.0,    2.0,   28.0,   22.0,   16.0,    8.0],
MOL_BASE = [
    ["YOUTUBE",                        151.0,   16.0,  135.0,  110.0,   88.0,   56.0],
    ["META",                           135.0,   22.0,  113.0,   92.0,   72.0,   38.0],
    ["TIKTOK",                         116.0,    1.0,  115.0,   95.0,   78.0,   58.0],
    ["M1 (Moldova 1)",                 112.0,   38.0,   74.0,   48.0,   31.0,   16.0],
    ["NETFLIX",                         81.0,    5.0,   76.0,   62.0,   44.0,   22.0],
    ["PRO TV MOLDOVA (W/ LEAKED VOYO)", 77.0,  24.0,   53.0,   36.0,   24.0,   11.0],
    ["JURNAL TV",                       71.0,   24.0,   47.0,   30.0,   19.0,   10.0],
    ["AMAZON",                          56.0,    4.0,   52.0,   41.0,   29.0,   15.0],
    ["DISNEY",                          30.0,    2.0,   28.0,   22.0,   16.0,    8.0],
MOL_BASE = [
    ["YOUTUBE",                        151.0,   16.0,  135.0,  110.0,   88.0,   56.0],
    ["META",                           135.0,   22.0,  113.0,   92.0,   72.0,   38.0],
    ["TIKTOK",                         116.0,    1.0,  115.0,   95.0,   78.0,   58.0],
    ["M1 (Moldova 1)",                 112.0,   38.0,   74.0,   48.0,   31.0,   16.0],
    ["NETFLIX",                         81.0,    5.0,   76.0,   62.0,   44.0,   22.0],
    ["PRO TV MOLDOVA (W/ LEAKED VOYO)", 77.0,  24.0,   53.0,   36.0,   24.0,   11.0],
    ["JURNAL TV",                       71.0,   24.0,   47.0,   30.0,   19.0,   10.0],
    ["AMAZON",                          56.0,    4.0,   52.0,   41.0,   29.0,   15.0],
    ["DISNEY",                          30.0,    2.0,   28.0,   22.0,   16.0,    8.0],
MOL_BASE = [
    ["YOUTUBE",                        151.0,   16.0,  135.0,  110.0,   88.0,   56.0],
    ["META",                           135.0,   22.0,  113.0,   92.0,   72.0,   38.0],
    ["TIKTOK",                         116.0,    1.0,  115.0,   95.0,   78.0,   58.0],
    ["M1 (Moldova 1)",                 112.0,   38.0,   74.0,   48.0,   31.0,   16.0],
    ["NETFLIX",                         81.0,    5.0,   76.0,   62.0,   44.0,   22.0],
    ["PRO TV MOLDOVA (W/ LEAKED VOYO)", 77.0,  24.0,   53.0,   36.0,   24.0,   11.0],
    ["JURNAL TV",                       71.0,   24.0,   47.0,   30.0,   19.0,   10.0],
    ["AMAZON",                          56.0,    4.0,   52.0,   41.0,   29.0,   15.0],
    ["DISNEY",                          30.0,    2.0,   28.0,   22.0,   16.0,    8.0],
    ["WBD",                             22.0,    1.0,   21.0,   16.0,   12.0,    6.0]
]

NOR_BASE = [
    ["META", 388.4, 152.6, 235.8, 181.2, 129.6, 65.8],
    ["NRK (Norsk Riksk.)", 248.6, 142.4, 106.2, 66.8, 40.4, 19.4],
    ["TV2 NORGE", 224.8, 114.2, 110.6, 72.4, 46.8, 22.6],
    ["YOUTUBE", 184.2, 51.4, 132.8, 95.6, 68.8, 34.8],
    ["NETFLIX", 162.4, 30.8, 131.6, 102.4, 70.4, 34.6],
    ["TIKTOK", 136.8, 8.8, 128.0, 98.4, 76.2, 52.4],
    ["AMAZON", 102.4, 20.6, 81.8, 63.4, 45.8, 24.2],
    ["DISNEY", 61.2, 11.8, 49.4, 37.2, 26.2, 13.6],
    ["VIAPLAY GROUP", 58.6, 16.4, 42.2, 31.2, 20.6, 9.8],
    ["WBD", 46.6, 9.2, 37.4, 28.4, 19.2, 10.6]
]

RO_BASE = [
    ["META", 1486.4, 482.6, 1003.8, 768.4, 542.8, 284.6],
    ["YOUTUBE", 1042.8, 214.6, 828.2, 654.8, 512.4, 318.6],
    ["TIKTOK", 912.6, 38.4, 874.2, 712.8, 576.4, 418.2],
    ["PROTV (W/ VOYO)", 684.2, 286.4, 397.8, 258.4, 164.2, 82.4],
    ["NETFLIX", 594.8, 64.2, 530.6, 424.8, 302.6, 152.4],
    ["ANTENA TV GROUP", 542.6, 218.4, 324.2, 224.6, 146.8, 71.4],
    ["TVR", 486.4, 264.8, 221.6, 142.8, 91.4, 45.8],
    ["AMAZON", 348.2, 34.6, 313.6, 244.2, 174.8, 92.4],
    ["DISNEY", 198.4, 21.2, 177.2, 136.4, 98.2, 50.8],
    ["WBD (MAX)", 152.6, 16.8, 135.8, 103.2, 74.2, 39.4]
]

SV_BASE = [
    ["STVR (Slovenská tel.)",          245.0,  125.0,  120.0,   75.0,   45.0,   22.0],
    ["META",                           225.0,   48.0,  177.0,  140.0,  102.0,   50.0],
    ["MARKÍZA GROUP (W/ VOYO)",        219.0,   95.0,  124.0,   84.0,   53.0,   26.0],
    ["YOUTUBE",                        185.0,   45.0,  140.0,  100.0,   72.0,   36.0],
    ["JOJ GROUP",                      139.0,   74.0,   65.0,   40.0,   24.0,   11.0],
    ["NETFLIX",                        109.0,   15.0,   94.0,   72.0,   48.0,   23.0],
    ["TIKTOK",                         105.0,    3.0,  102.0,   76.0,   58.0,   42.0],
    ["AMAZON",                          80.0,   12.0,   68.0,   52.0,   37.0,   19.0],
    ["DISNEY",                          47.0,    7.0,   40.0,   30.0,   21.0,   11.0],
    ["WBD",                             36.0,    5.0,   31.0,   24.0,   16.0,    8.0]
]

SLE_BASE = [
    ["RTVSLO (Radiotel Slovenija)",    142.0,   68.0,   74.0,   48.0,   30.0,   15.0],
    ["YOUTUBE",                        116.0,   24.0,   92.0,   72.0,   55.0,   34.0],
    ["META",                           115.0,   24.0,  101.0,   81.0,   60.0,   31.0],
    ["PRO PLUS (POP TV / VOYO)",       112.0,   48.0,   64.0,   44.0,   28.0,   14.0],
    ["TIKTOK",                          77.0,    1.0,   76.0,   61.0,   48.0,   34.0],
    ["NETFLIX",                         66.0,    8.0,   58.0,   46.0,   32.0,   16.0],
    ["AMAZON",                          47.0,    5.0,   42.0,   34.0,   24.0,   13.0],
    ["DISNEY",                          27.0,    3.0,   24.0,   19.0,   13.0,    7.0],
    ["WBD",                             20.0,    2.0,   18.0,   14.0,   10.0,    5.0]
]

SK_BASE = [
    ["YOUTUBE", 1284.6, 268.4, 1016.2, 718.4, 512.6, 274.8],
    ["META", 1042.8, 312.6, 730.2, 568.4, 412.6, 204.2],
    ["KBS", 748.4, 396.2, 352.2, 212.4, 124.6, 58.4],
    ["NETFLIX", 692.6, 94.8, 597.8, 468.4, 312.6, 134.8],
    ["MBC", 584.2, 312.4, 271.8, 164.2, 98.4, 46.8],
    ["SBS", 536.4, 278.6, 257.8, 152.4, 94.2, 43.6],
    ["TIKTOK", 512.8, 28.4, 484.4, 356.2, 256.8, 172.4],
    ["CJ ENM", 418.6, 168.4, 250.2, 156.4, 94.8, 45.2],
    ["AMAZON", 374.2, 44.6, 329.6, 256.4, 178.6, 86.8],
    ["TVING", 368.4, 54.8, 313.6, 241.2, 164.8, 78.4],
    ["WAVVE", 312.6, 68.4, 244.2, 176.8, 114.2, 54.8],
    ["JTBC", 268.4, 124.6, 143.8, 92.4, 57.6, 28.4],
    ["DISNEY", 208.6, 28.4, 180.2, 138.6, 96.8, 50.8],
    ["WBD", 154.4, 19.8, 134.6, 106.4, 74.2, 37.2]
]

SWE_BASE = [
    ["META", 612.4, 238.6, 373.8, 294.2, 212.6, 108.4],
    ["SVT (Sveriges Tel.)", 364.8, 196.4, 168.4, 106.8, 67.4, 31.8],
    ["YOUTUBE", 358.2, 94.6, 263.6, 192.4, 141.2, 73.6],
    ["NETFLIX", 318.6, 56.4, 262.2, 202.4, 138.2, 68.8],
    ["TV4 MEDIA", 248.4, 132.6, 115.8, 72.4, 44.6, 20.4],
    ["TIKTOK", 242.6, 14.8, 227.8, 174.2, 136.4, 96.8],
    ["AMAZON", 194.8, 36.4, 158.4, 122.6, 86.4, 46.8],
    ["VIAPLAY GROUP", 142.6, 31.8, 110.8, 84.2, 57.6, 28.4],
    ["DISNEY", 106.4, 19.6, 86.8, 68.4, 45.8, 25.4],
    ["WBD", 84.2, 15.8, 68.4, 52.6, 36.2, 19.8]
]

bullet_base64 = ""
if os.path.exists("planet_bullet.png"):
    with open("planet_bullet.png", "rb") as b_f: bullet_base64 = base64.b64encode(b_f.read()).decode()
st.html("""
    <style>
    span[data-testid='stWidgetLabel'] p, button[data-testid='stBaseButton-secondary'] p, [data-baseweb='tab'] p {
        position: relative; padding-left: 1.5rem !important;
    }
    """ + (f"""span[data-testid='stWidgetLabel'] p::before, button[data-testid='stBaseButton-secondary'] p::before, [data-baseweb='tab'] p::before {{
        content: ''; position: absolute; left: 0; top: 50%; transform: translateY(-50%); width: 16px; height: 16px; background-size: contain; background-repeat: no-repeat;
        background-image: url('data:image/png;base64,{bullet_base64}') !important;
    }}""" if bullet_base64 else "") + """
    div[data-testid="stDataFrame"] {
        width: 100% !important;
        overflow-x: auto !important;
    }
    div[data-testid="stDataFrame"] data-grid {
        min-width: 820px !important;
    }
    </style>
    """)
st.sidebar.markdown(
    "<p style='font-size: 0.82rem; font-weight: normal; font-style: normal; color: #dddddd; margin-bottom: 0.75rem; text-align: center; letter-spacing: 0.05em;'> "
    "ECSAI: pronounced EE-say"
    "</p>", 
    unsafe_allow_html=True
)
logo_base64 = ""
if os.path.exists("eshap_map.png"):
    with open("eshap_map.png", "rb") as img_f: logo_base64 = base64.b64encode(img_f.read()).decode()
if logo_base64:
    st.sidebar.html("""
        <style>
        div.sidebar-logo-container { width: 100% !important; margin: 0 0 0.5rem 0 !important; padding: 0 !important; text-align: center !important; }
        div.sidebar-logo-container img { max-width: 100% !important; height: auto !important; }
        </style>
        <div class="sidebar-logo-container"><a href="https://eshap.substack.com/p/eshap-index-report" target="_blank"><img src="data:image/png;base64,""" + logo_base64 + """"></a></div>
        """)

merge_meta = st.sidebar.toggle("Consolidate Instagram/Facebook into Meta", value=False, key="meta_toggle_top")
st.sidebar.markdown("<div style='margin-bottom: 0.75rem;'></div>", unsafe_allow_html=True)
st.html("""
    <style>
    section[data-testid="stSidebar"] { background-color: #4A4A4A !important; }
    section[data-testid="stSidebar"] h1, section[data-testid="stSidebar"] h2, section[data-testid="stSidebar"] h3,
    section[data-testid="stSidebar"] p, section[data-testid="stSidebar"] span, section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] div, div[data-testid="stWidgetLabel"] > label p { color: #ffffff !important; }
    g[class*="role-axis"] text { font-weight: bold !important; font-size: 11px !important; }
    .eshap-subhead-text { color: #FF0000 !important; }
    
    button[data-testid="stBaseButton-secondary"] {
        color: #111111 !important;
        background-color: #ffffff !important;
        border: 1px solid #cccccc !important;
        font-weight: bold !important;
    }
    button[data-testid="stBaseButton-secondary"] p {
        color: #111111 !important;
        font-weight: bold !important;
    }
    button[data-testid="stBaseButton-secondary"]:hover {
        background-color: #eeeeee !important;
        border-color: #999999 !important;
    }
    </style>
    """)

st.header("ESHAP Cross Screen Attention Index (ECSAI)")

st.markdown(
    "<p class='eshap-subhead-text' style='font-size: 0.9rem; font-weight: bold; margin-top: -1rem; margin-bottom: 0.5rem; font-style: normal;'>"
    "The Definitive Zero-Sum Scale For Total Attention From Media's Official Cartographer"
    "</p>", 
    unsafe_allow_html=True
)

st.markdown("For full analysis: **[Media War & Peace](https://eshap.substack.com/p/eshap-index-report)**")
st.html("<style>div[data-testid='stSidebarNav'] + div, div[data-testid='stRadio'] > div { gap: 0.25rem !important; padding: 0 !important; } div[data-testid='stRadio'] label p { font-size: 0.88rem !important; margin: 0 !important; }</style>")
def handle_market_switch_callback():
    st.session_state.reset_id = st.session_state.get('reset_id', 0) + 1

# 1. Define the raw unsorted list of options
raw_market_list = [
    "Global Overview", "United States", "Brazil", "Mexico", "Germany", "United Kingdom", "France", "Italy", "Spain",
    "Canada", "India", "Japan", "South Korea", "Denmark", "Sweden", "Norway", "Finland", "Slovakia", "Slovenia", 
    "Croatia", "Bulgaria", "Romania", "Moldova", "Czech Republic"
]

# 2. Extract and sort all country choices alphabetically while keeping Global Overview separate
sorted_countries = sorted([m for m in raw_market_list if m != "Global Overview"])

# 3. Combine them back so Global Overview remains index 0, followed by A-Z territories
alphabetical_market_list = ["Global Overview"] + sorted_countries

# 4. Render the clean alphabetical selection menu
market_choice = st.sidebar.radio(
    "Territory", 
    alphabetical_market_list, 
    key="market_choice_sync",
    on_change=handle_market_switch_callback
)

cols = ["Platform/Publisher", "P13+", "55+ GenX+", "13-54 Majority", "13-44 NextGen", "13-34 Youth", "13-24 GenA/Z"]
if market_choice == "Global Overview": df_matrix = None
elif market_choice == "United States": df_matrix = pd.DataFrame(US_BASE, columns=cols)
elif market_choice == "France": df_matrix = pd.DataFrame(FR_BASE, columns=cols)
elif market_choice == "United Kingdom": df_matrix = pd.DataFrame(UK_BASE, columns=cols)
elif market_choice == "Italy": df_matrix = pd.DataFrame(IT_BASE, columns=cols)
elif market_choice == "Germany": df_matrix = pd.DataFrame(DE_BASE, columns=cols)
elif market_choice == "Spain": df_matrix = pd.DataFrame(ES_BASE, columns=cols)
elif market_choice == "Brazil": df_matrix = pd.DataFrame(BR_BASE, columns=cols)
elif market_choice == "Mexico": df_matrix = pd.DataFrame(MX_BASE, columns=cols)
elif market_choice == "Canada": df_matrix = pd.DataFrame(CA_BASE, columns=cols)
elif market_choice == "India": df_matrix = pd.DataFrame(IN_BASE, columns=cols)
elif market_choice == "Japan": df_matrix = pd.DataFrame(JP_BASE, columns=cols)
elif market_choice == "South Korea": df_matrix = pd.DataFrame(SK_BASE, columns=cols)
elif market_choice == "Denmark": df_matrix = pd.DataFrame(DEN_BASE, columns=cols)
elif market_choice == "Sweden": df_matrix = pd.DataFrame(SWE_BASE, columns=cols)
elif market_choice == "Norway": df_matrix = pd.DataFrame(NOR_BASE, columns=cols)
elif market_choice == "Finland": df_matrix = pd.DataFrame(FIN_BASE, columns=cols)
elif market_choice == "Slovakia": df_matrix = pd.DataFrame(SV_BASE, columns=cols)
elif market_choice == "Slovenia": df_matrix = pd.DataFrame(SLE_BASE, columns=cols)
elif market_choice == "Croatia": df_matrix = pd.DataFrame(CRO_BASE, columns=cols)
elif market_choice == "Bulgaria": df_matrix = pd.DataFrame(BG_BASE, columns=cols)
elif market_choice == "Romania": df_matrix = pd.DataFrame(RO_BASE, columns=cols)
elif market_choice == "Moldova": df_matrix = pd.DataFrame(MOL_BASE, columns=cols)
else: df_matrix = pd.DataFrame(CR_BASE, columns=cols)
if df_matrix is not None:
    if merge_meta:
        meta_rows = df_matrix[df_matrix["Platform/Publisher"].isin(["INSTAGRAM", "FACEBOOK"])]
        non_meta_df = df_matrix[~df_matrix["Platform/Publisher"].isin(["INSTAGRAM", "FACEBOOK"])]
        if not meta_rows.empty:
            summed_vals = meta_rows[cols[1:]].sum().tolist()
            df_matrix = pd.concat([non_meta_df, pd.DataFrame([["META"] + summed_vals], columns=cols)], ignore_index=True).sort_values(by="P13+", ascending=False).reset_index(drop=True)

    df_matrix[cols[1:]] = df_matrix[cols[1:]].astype(float)
    df_matrix["Platform/Publisher"] = df_matrix["Platform/Publisher"].replace({
        "TELEVISAUNIVISION": "TVSA/UNI", "SBT (SISTEMA BRASILEIRO DE TELEVISAO)": "SBT (BRAZIL)",
        "MEDIASET ESPANA": "MEDIASET ES", "MFE (MEDIASET)": "MFE", "GROUPO RECORD": "GROUPO RECORD"
    })
    df_static_base = df_matrix.copy()

    st.sidebar.markdown("### Test Market Share Shifts - Add/Subtract Attention And See Where It Would Be Reallocated")
    st.sidebar.markdown("<h2 style='color: #FF0000; margin-top: -0.5rem; margin-bottom: 0.5rem;'>MILLIONS OF HOURS</h2>", unsafe_allow_html=True)
if df_matrix is not None:
    user_shifts = {}
    for entity in df_matrix["Platform/Publisher"].unique():
        user_shifts[entity] = st.sidebar.slider(f"{entity} Shift Impact", -200.0, 200.0, 0.0, 5.0, key=f"{entity}_{st.session_state.get('reset_id', 0)}")

    if st.sidebar.button("Reset Defaults"):
        st.session_state.reset_id = st.session_state.get('reset_id', 0) + 1
        st.rerun()

    st.sidebar.markdown("<p style='font-size: 0.8rem; font-style: italic; color: #dddddd; margin-top: 1.5rem; line-height: 1.45;'>Time is not infinite. In a snapshot -- this index -- where population and time are constants, when attention shifts to one platform, it must come from somewhere else. These sliders adjust the whole based on adjustments made to any one.</p>", unsafe_allow_html=True)
else:
    user_shifts = {}
if df_matrix is not None:
    active_shifts = {k: float(v) for k, v in user_shifts.items() if v != 0.0}
    actual_shifted_hours = 0.0
    
    if active_shifts:
        for entity, shift_val in active_shifts.items():
            idx = df_matrix[df_matrix["Platform/Publisher"] == entity].index
            if len(idx) > 0:
                p13_orig = float(df_static_base.loc[idx, "P13+"].iloc[0])
                adj_p13 = max(0.0, p13_orig + shift_val)
                
                # Lock the actual physical delta to prevent mathematical leaks
                actual_shifted_hours += (adj_p13 - p13_orig)
                
                ratio = adj_p13 / p13_orig if p13_orig > 0 else 1.0
                df_matrix.loc[idx, "P13+"] = adj_p13
                df_matrix.loc[idx, "13-54 Majority"] = max(0.0, adj_p13 - float(df_static_base.loc[idx, "55+ GenX+"].iloc[0]))
                for c in ["13-44 NextGen", "13-34 Youth", "13-24 GenA/Z"]:
                    df_matrix.loc[idx, c] = float(df_static_base.loc[idx, c].iloc[0]) * ratio

    if abs(actual_shifted_hours) > 0.01:
        non_shifted_mask = ~df_matrix["Platform/Publisher"].isin(active_shifts.keys())
        total_non_shifted_pool = float(df_static_base[non_shifted_mask]["P13+"].sum())
        if total_non_shifted_pool > 0.0:
            for entity in df_static_base[non_shifted_mask]["Platform/Publisher"].unique():
                idx = df_matrix[df_matrix["Platform/Publisher"] == entity].index
                if len(idx) > 0:
                    p13_orig_val = float(df_static_base.loc[idx, "P13+"].iloc[0])
                    # Reallocate using the verified physical hours constant
                    ratio = max(0.0, p13_orig_val + (-actual_shifted_hours * (p13_orig_val / total_non_shifted_pool))) / p13_orig_val if p13_orig_val > 0.0 else 1.0
                    df_matrix.loc[idx, "P13+"] = p13_orig_val * ratio
                    df_matrix.loc[idx, "13-54 Majority"] = max(0.0, (p13_orig_val * ratio) - float(df_static_base.loc[idx, "55+ GenX+"].iloc[0]))
                    for c in ["13-44 NextGen", "13-34 Youth", "13-24 GenA/Z"]:
                        df_matrix.loc[idx, c] = float(df_static_base.loc[idx, c].iloc[0]) * ratio

    df_matrix[cols[1:]] = df_matrix[cols[1:]].round(1)
flag_icon = {
    "Global Overview": "🌐", "United States": "🇺🇸", "Germany": "🇩🇪", 
    "United Kingdom": "🇬🇧", "France": "🇫🇷", "Italy": "🇮🇹", 
    "Spain": "🇪🇸", "Brazil": "🇧🇷", "Mexico": "🇲🇽", "Canada": "🇨🇦",
    "India": "🇮🇳", "Japan": "🇯🇵", "South Korea": "🇰🇷", "Denmark": "🇩🇰",
    "Sweden": "🇸🇪", "Norway": "🇳🇴", "Finland": "🇫🇮", "Slovakia": "🇸🇰",
    "Slovenia": "🇸🇮", "Croatia": "🇭🇷", "Bulgaria": "🇧🇬", "Romania": "🇷🇴",
    "Moldova": "🇲🇩", "Czech Republic": "🇨🇿"
}.get(market_choice, "🇺🇸")

tab_labels = ["CSAI Interactive Index Matrix", "Why ECSAI?", "ECSAI FAQs", "Index Architecture & Methodology"]
tab1, tab2, tab3, tab4 = st.tabs(tab_labels)
with tab1:
    if market_choice == "Global Overview":
        st.subheader("THE GLOBAL INDEX")
        st.markdown(
            "What happens when we drop the pretense that TV is premium and social video is not? "
            "What becomes of the mainstream mindset when we take down the silo walls and measure Media "
            "consumption not BY device, but rather ACROSS devices? Turns out, a lot. Which is why we "
            "embarked on this mission to measure it all, side-by-side."
        )
        
        if os.path.exists("global_index_13+.png"):
            st.image("global_index_13+.png", caption="CROSS-SCREEN ATTENTION INDEX - GLOBAL SHARE OF ATTENTION: P13+ (DEC 2025 - MAY 2026)", use_container_width=True)
        else:
            st.warning("⚠️ `global_index_13+.png` asset missing from repository folder.")
        st.markdown("Look at this chart.")
        st.markdown(
            "You can see the share of consumer attention, spread across all eight regions in The Index, for all "
            "people 13+. Note that the Local Legacy Media index is ALL local traditional Media from these "
            "eight regions, combined, and compared to the rest of the global players on the chart. Note also "
            "that for total attention, for all fourteen of the legacy media platforms across all eight regions, lose "
            "the battle for cross-screen attention to the global attention champ, YouTube."
        )
        st.markdown(
            "More importantly, this is total attention paid (not total people watching), for all people 13+ in "
            "these regions. When we ZOOM IN and look at how the majority of humans on earth, consumer media..."
        )
        if os.path.exists("global_index_13-54.png"):
            st.image("global_index_13-54.png", caption="CROSS-SCREEN ATTENTION INDEX - GLOBAL SHARE OF ATTENTION: P13-54 (DEC 2025 - MAY 2026)", use_container_width=True)
        else:
            st.warning("⚠️ `global_index_13-54.png` asset missing from repository folder.")
        st.markdown(
            "##### **Of all the data in this report, the most crucial datapoint is this: 82% of the world population — 73% of the people in these eight regions — are now under 54.**"
        )
        st.markdown(
            "This new index reveals that Legacy TV relies, almost entirely, on the shrinking minority of our "
            "most senior citizens watching the same stuff, over and over and over, throwing off the balance of "
            "measured video consumption. When you remove that dying demographic (of which I am, myself, "
            "solidly a member), the combined fourteen Legacy outlets in this index are surpassed — handily — "
            "by YouTube, Netflix, and TikTok."
        )
        st.markdown(
            "##### **Even more eye-opening: Across these countries, YouTube garners more attention among people 13-54 than Disney, Disco Bros, Paramount, NBCU, and FOX — combined.**"
        )
        st.markdown(
            "##### **TikTok beats all other platforms except YouTube for attention paid, including Netflix, and Local Legacy Media.**"
        )
        st.markdown(
            "But this zoomed-out global view is not truly actionable, nor the point of this new index. Rather, "
            "our intent with this new, free, interactive, user-driven index, is to provide a strategic fiscal and "
            "investment planning compass for *each* of these regions."
        )
        st.markdown(
            "The ESHAP Cross-Screen Attention Index is hard-wired with data for total cross-device "
            "attention, for France, Germany, Brazil, Mexico, UK, France, Italy, Spain, and the US, from December 2025 "
            "through May 2026."
        )
        st.markdown("**The ECSAI is the first zero-sum, wholly deduplicated map of human attention in history.**")
        st.markdown(
            "It shows the total hours of attention paid to each platform, side-by-side, accounting for daily "
            "human attention as a finite resource, which cannot be divided between screens. If someone is "
            "looking at TV, even if they have a phone in their hand, the time is allocated to the television. If "
            "someone is scrolling TikTok, even if the TV is on in the room, that attention is apportioned to the "
            "phone, while the TV not being watched is discounted."
        )
        
        if os.path.exists("us_index_13-54.png"):
            st.image("us_index_13-54.png", caption="CROSS-SCREEN ATTENTION INDEX - US MONTHLY TIME: P13-54 (SOURCE: NIELSEN, COMSCORE, GWI, FCC)", use_container_width=True)
        else:
            st.warning("⚠️ `us_index_13-54.png` asset missing from repository folder.")
        st.markdown(
            "While Trad Media continues to cling to an aging audience, **in ALL EIGHT MAJOR REGIONS**, even "
            "where Legacy Media is deeply entrenched in the free Media culture, and protected by local "
            "regulations, among the 13-54 majority YouTube is the most used platform, by a sizable margin. "
            "Netflix plays well across all eight regions, but among 13-54 and all the younger demos, especially "
            "with Millennials, Gen Z, and Gen A, in most of these areas, TikTok outpaces Netflix, and all other comers."
        )
        st.markdown(
            "##### **In fact, as this new data shows for the first time, in many regions — particularly in the US — while YouTube is tops in total attention, TikTok actually beats YouTube among Gen Z and Gen A (consumers 13-34).**"
        )
        
        c1, c2 = st.columns(2)
        with c1:
            if os.path.exists("us_index_13-34.png"): st.image("us_index_13-34.png", caption="US TOTAL ATTENTION: P13-34", use_container_width=True)
            else: st.warning("⚠️ `us_index_13-34.png` missing.")
        with c2:
            if os.path.exists("us_index_13-24.png"): st.image("us_index_13-24.png", caption="US TOTAL ATTENTION: P13-24", use_container_width=True)
            else: st.warning("⚠️ `us_index_13-24.png` missing.")
        st.markdown(
            "And this, right here, is precisely why we need a Cross-Screen Index. No one else is measuring "
            "all these platforms, side by side, on all devices. So, the industry get easily distracted by flaccid "
            "signposts that tells us “YouTube is #1 on TV!” (with P2+ and without counting phones, laptops, "
            "or tablets)."
        )
        st.markdown(
            "Traditional currencies track the device canvas; they do not track the human. They count a "
            "television playing to a room as an absolute, while treating a high-intensity mobile session that "
            "requires active thumb-and-eye engagement to exist as \"digital noise.\" This is a collective "
            "industry blindness. Legacy tracking systems want you to look at media through isolated reach "
            "silos — treating an open screen in an empty room as equal to an active, single-screen consumer "
            "focus."
        )
        st.markdown(
            "So much of our Media measurement investment is spent measuring television "
            "viewing — even when that TV is not being watched. As a result, the Media "
            "Industrial complex spends a disproportionate amount of time, energy and "
            "resources fighting over control of a screen that *only captures 40% of video "
            "consumption*. That's not just bad business; it's a suicide mission."
        )
        st.markdown(
            "The Index is designed to prevent that — designed to show, specifically, where the entirety of "
            "consumer attention is actually being paid, so that Media professionals can invest in content, "
            "advertising, overhead, and infrastructure, accordingly."
        )
        st.markdown(
            "Each quarter, we will update the ECSAI (pronounced EE-say) with new data, on a rolling six "
            "months basis. Simultaneously, we will drop an Index Report, on [Media War & Peace](https://eshap.substack.com/), "
            "with deep analysis of the data and the trends, right here on Substack."
        )
        st.markdown(
            "This is different from other measurement offerings, which provide small, irrelevant glimpses of "
            "data for free, then charge clients millions to fund it, while keeping the vast majority of us who "
            "work in Media in the dark. This incentivizes the measurement industrial complex to keep our "
            "data in silos, dividing and double-counting consumer attention."
        )
        st.markdown(
            "When we embark on projects like this, we start fresh. No preconceptions. No confirmation bias. "
            "We let the data give us the plot, then we tell the story. This is, by far, our most ambitious data "
            "endeavor yet. It's a mountain of data and it tells a remarkable story about the future of Media "
            "based on the actual needs of real consumers. We will keep following the data where it leads us."
        )
        st.markdown(
            "<p style='font-size: 0.95rem; font-weight: bold; line-height: 1.5;'>Take The ECSAI for a test drive! "
            "Let us know what you think at <a href='mailto:info@eshap.tv' style='color: #007bff; text-decoration: underline; "
            "font-weight: bold;'>info@eshap.tv</a>.<br><br>And, please, don't forget to take some time to enjoy your day!"
            "<br><br>ESHAP</p>", 
            unsafe_allow_html=True
        )
    else:
        st.subheader(f"Cross-Screen Attention Tracker: {flag_icon} {market_choice}")
        st.markdown("#### Interactive Visual Share Map")
        st.markdown("<p style='font-size: 0.92rem; font-weight: bold; font-style: italic; color: #FF0000; margin-top: -0.5rem; margin-bottom: 0.75rem;'>MILLIONS OF HOURS</p>", unsafe_allow_html=True)
        
        st.html("<style>div[data-testid='stRadio'] > div { gap: 1.5rem !important; } div[data-testid='stRadio'] label p { font-size: 0.95rem !important; white-space: nowrap !important; }</style>")
        demo_columns = [col for col in df_matrix.columns if col != "Platform/Publisher"]
        selected_demo = st.radio("Select Demographic Cohort to Isolate in Bar Chart:", options=demo_columns, horizontal=True)
        
        chart_df = df_matrix.copy()
        chart_df["Platform/Publisher"] = chart_df["Platform/Publisher"].replace({"GROUPO RECORD": "RECORD"})
        chart_df_fixed = chart_df.set_index("Platform/Publisher")
        st.bar_chart(chart_df_fixed[[selected_demo]], horizontal=True, height=380, use_container_width=True, color="#FF0000")
            
        st.write("---")
        st.markdown("#### Cross Screen Attention Ledger")
        st.markdown("<p style='font-size: 0.92rem; font-weight: bold; font-style: italic; color: #FF0000; margin-top: -0.5rem; margin-bottom: 0.75rem;'>MILLIONS OF HOURS</p>", unsafe_allow_html=True)
        st.dataframe(df_matrix, use_container_width=True, hide_index=True)
        st.write("")
        
        if market_choice == "Brazil":
            st.markdown("<p style='font-size: 0.82rem; font-style: italic; color: #444444; margin-top: 0.5rem; line-height: 1.4;'><strong>Cross Screen Attention Ledger: BRAZIL</strong><br>Platform totals represent unified corporate parent structures. Grupo Globo incorporates all Globoplay streaming telemetry. WBD fully encapsulates Max sessions and TNT Sports premium footprints. Concurrent multi-screening duplication and passive device use discounted.</p>", unsafe_allow_html=True)
        elif market_choice == "Mexico":
            st.markdown("<p style='font-size: 0.82rem; font-style: italic; color: #444444; margin-top: 0.5rem; line-height: 1.4;'><strong>Cross Screen Attention Ledger: MEXICO</strong><br>Platform totals represent unified corporate parent structures. TelevisaUnivision incorporates all ViX streaming telemetry. YouTube and mobile digital baselines natively absorb all open-distribution and telco-bundled attention siphons, including consolidated cross-screen volumes for Claro Sports and Uno TV. Concurrent multi-screening duplication and passive device use discounted.</p>", unsafe_allow_html=True)
        elif market_choice in ["France", "Germany", "United Kingdom", "Italy", "Spain"]:
            st.markdown(f"<p style='font-size: 0.82rem; font-style: italic; color: #444444; margin-top: 0.5rem; line-height: 1.4;'><strong>Cross Screen Attention Ledger: {market_choice.upper()}</strong><br>Platform totals represent unified holding corporate structures. Traditional TV volumes are scaled using audited single-screen panel metrics from regional state-backed systems (including BARB, Médiamétrie, and Agf/Gfk) and balanced against hardware-level handset logs. Multi-screening and background device noise programmatically flattened through duplication discounts to retain zero-sum integrity.</p>", unsafe_allow_html=True)
        else:
            st.markdown(f"<p style='font-size: 0.82rem; font-style: italic; color: #444444; margin-top: 0.5rem; line-height: 1.4;'><strong>Cross Screen Attention Ledger: {market_choice.upper()}</strong><br>Platform totals represent unified holding corporate structures. Traditional TV volumes are scaled using audited single-screen panel metrics from regional state-backed systems balanced against hardware-level handset logs. Multi-screening and background device noise programmatically flattened through duplication discounts to retain zero-sum integrity.</p>", unsafe_allow_html=True)
            
        st.download_button(label="Export Current Ledger to CSV", data=df_matrix.to_csv(index=False).encode('utf-8'), file_name=f"ESHAP_CSAI_Ledger_{market_choice.replace(' ', '_')}_2026.csv", mime="text/csv", use_container_width=True)
with tab2:
    st.markdown(
        "<div style='text-align: center; line-height: 0.95; margin-bottom: 1.5rem;'>\n"
        "<h2 style='margin: 0; padding: 0; font-size: 1.8rem; font-weight: bold;'>WHY THE ECSAI?</h2>\n"
        "<h2 style='margin: 0; padding: 0; font-size: 1.8rem; font-weight: bold; color: #FF0000;'>BECAUSE HUMAN ATTENTION IS FINITE.</h2>\n"
        "<h2 style='margin: 0; padding: 0; font-size: 1.8rem; font-weight: bold;'>WE REALLY NEED TO TRACK IT THAT WAY.</h2>\n"
        "</div>",
        unsafe_allow_html=True
    )
    
    st.markdown("Let's face the raw reality of modern media consumption: our entire multi-billion-dollar industry is navigating by a map that does not match the earth.")
    st.markdown("For years, the measurement establishment has relied on a self-serving mythology called \"premium attention quality\" to protect hyper-inflated television CPMs. They want you to believe that a 75-inch living room screen playing high-end drama possesses an inherent, elite cognitive impact. But look at what is actually happening under that roof. While the expensive television glass functions as background wallpaper to an empty sofa, the human being you are trying to reach is in the toilet, actively holding, scrolling, unmuting, and binging vertical video on a smartphone feed.")
    st.markdown("Traditional currencies track the device canvas; they do not track the human. They count a television playing to a room as an absolute hit, while treating a high-intensity mobile session that requires active thumb-and-eye engagement to exist as \"low-tier digital noise.\" This is a collective industry blindness. Legacy tracking systems want you to look at media through isolated reach silos—treating an open screen in an empty room as equal to an active, single-screen consumer focus.")
    st.markdown("When other industry signposts try to offer insight into this cross-screen crisis, they show up with a mallet rather than a magnifying glass. They aggregate soft consumer diaries, build clunky additive charts where the human daily clock magically stretches past 24 hours, or offer micro-level campaign widgets that count how many seconds an ad was technically \"on screen.\" They are handing you a shovel to look at individual twigs while your entire forest is burning to the ground.")
    
    st.markdown(
        "<div style='text-align: center; line-height: 1.1; margin-top: 1rem; margin-bottom: 1.5rem;'>\n"
        "<p style='color: #FF0000; font-weight: bold; margin: 0; font-size: 1.05rem;'>TO BE CLEAR:</p>\n"
        "<p style='color: #FF0000; font-weight: bold; margin: 0; font-size: 1.05rem;'>THIS IS NOT A MEDIA BUYING MECHANISM.</p>\n"
        "<p style='color: #FF0000; font-weight: bold; margin: 0; font-size: 1.05rem;'>IT'S A STRATEGIC AND FISCAL PLANNING COMPASS.</p>\n"
        "</div>",
        unsafe_allow_html=True
    )
    
    st.markdown("The data is also clear: Since COVID and the arrival of TikTok, the phone has replaced the television as the center of video gravity. 60% of the world's video attention is now on mobile phones. If you are a media company and you are investing 100% of your budget on tv sets, you are mapping your course to irrelevancy and/or bankruptcy. So much of our measurement investment is spent on measuring television viewing - even when the TV is not being watched!")
    st.markdown("As a result, the Media Industrial complex spends a disproportionate amount of time, energy and resources fighting over control of a screen that ONLY captures 40% of video consumption. That's not just bad business; it's a suicide mission.")

    if os.path.exists("eshap_us_devices.png"): 
        st.image("eshap_us_devices.png", caption="Video Consumption Share By Device Ecosystem", use_container_width=True)
    else: 
        st.info("💡 *[Placeholder for eshap_us_devices.png: Video Consumption Share By Device Ecosystem]*")

    st.markdown("This real-world divergence isn't a theory; it is a measurable baseline. When tracking video share by device among US consumers, 59% of people point to their phone as the primary vehicle they use to watch video. Just 28% name the TV screen. When you pull back the demographic layers and look under the age of 55, this gap becomes a generational chasm. Two thirds of the video consumption by consumers under 55 is on smartphones, not TVs.")
    st.markdown("The ESHAP Cross-Screen Attention Index (ESCAI) introduces a completely new analytical paradigm to capture this shift. We didn't build a local programmatic tool to place an individual ad spot next Tuesday. To look at this index and ask how to execute a DSP trade is to confuse a compass with a shovel.")
    st.markdown("This scale is a macroeconomic strategy engine engineered for the C-suite to audit structural enterprise risk and investment. If your brand is allocating 60% of its capital to traditional glass viewing while our closed census time budget proves your active workforce demographic has permanently migrated its conscious time to a personal screen, that is an organizational asset failure.")
    st.markdown("ESCAI enforces the absolute laws of human physics. Human time is a non-elastic, zero-sum commodity—a closed market sponge. Every single hour gained by an algorithm is an hour permanently destroyed for a broadcast tower.")
    st.markdown("### THE ZERO-SUM SQUEEZE AND DIARY DE-DUPLICATION")
    st.markdown("This zero-sum squeeze is where the smooth, cross-screen blending actually happens. If we simply added the television hours to the digital hours, the market sponge would explode past the census ceiling due to concurrent multi-screening—a consumer scrolling on TikTok while the television plays a broadcast in the background. Our index model applies localized duplication coefficients derived from GWI Consumer Diaries and verified attention panels. These diaries track the exact percentage of a cohort that multi-screens daily (e.g., 77% of Gen Z in France).")
    st.markdown("The model uses this percentage to calculate a duplication discount factor. It treats human attention as a finite zero-sum resource: if the eye is looking at a smartphone screen, that fraction of time is physically subtracted from the traditional television glass volume. The digital hours (which require active, focused scrolling on a handheld device) are treated as hard, primary attention blocks. The background television glass hours are programmatically squeezed down until the entire multi-screen overlap is flattened and the duplication is erased. This prioritized single-screen eye focus is a primary reason background audio is not covered in this index.")
    st.markdown("### THE SEPARATION OF POWERS")
    st.markdown("To achieve this, the index operates on a strict Separation of Powers. We use a Sovereign Boundary Model where the hard quantitative ceilings are locked down entirely by currency-grade, hard telemetry logs (Nielsen, BARB, Médiamétrie, Comscore). The index does not ask consumers how many hours they watched; it uses codified telemetry to establish total volume. Behavioral data from GWI Consumer Diaries is introduced strictly as a coefficient matrix to calculate the mathematical overlap when two devices are running in the same room. We use behavioral data solely to map the friction points where those macro volumes intersect. Legacy currencies rely on passive boxes in empty rooms, counting a television playing to an empty sofa as a hit. We use behavioral data to verify human presence and device co-activity, injecting human reality back into blind hardware metrics.")
    st.markdown("### PLEASE LOOK AT THE METHODOLOGY BLUEPRINTS AND SOURCE MATRICES FOR MORE DETAILS ON HOW WE BUILT THIS MODEL.")
    st.markdown("Perhaps the most important point for our industry: We didn't invent new numbers, and we didn't hide our math inside a proprietary black box. Every data point used to build this scale sits legitimately out in the open public domain, scattered across public broadcaster annual disclosures, investor relations filings, and sovereign regulatory white papers. Anyone could theoretically download these records and combine them to see the true division of human time for which they are competing. Until now, however, no one has.")
    st.markdown("Why? Because our industry incentivizes legacy silos. Because, among the most traditional of media and measurement experts, there is widespread fear of finding out how our consumers are actually spending their time and which half of their budgets are being wasted. The current system of content distribution and measurement is built by and for those who profit directly from it, whether or not it actually works. We have built what we believe is the ultimate \"Attention Model,\" the first index to track the actual behavior of humans across all the screens they use and account for their attention in a way that helps us all map a course for the future of media.")
    st.markdown("We will update this index monthly, on a rolling six months basis. Simultaneously, we will drop analysis of the latest data on **[Media War & Peace](https://eshap.substack.com/)**.")
    st.markdown("This is a FREE platform. This public project is very open to your feedback and critique as we continually improve this product to meet the needs of the media community.")
    st.markdown("Thanks for your attention!")
    st.markdown("**ESHAP**")
with tab3:
    st.subheader("ECSAI Frequently Asked Questions (FAQs)")
    st.markdown("#### **Q: HOW DID WE CHOOSE THE VARIOUS COMBINATION OF SOURCES FOR THE INDEX ACROSS THE REGIONS?**")
    st.markdown("To establish an unassailable cross-border baseline, data sources for each country were selected based on three strict criteria: sovereign regulatory authority, parent corporate transparency, and audited single-screen telemetry. Rather than relying on soft consumer opinion surveys, the index exclusively ingests data from official state census registries (such as INSEE, Destatis, and the ONS) for macro population controls, alongside published annual disclosures from public service broadcasters and quarterly investor relations filings from publicly traded tech titans. To bridge the traditional glass and mobile screen gap, these baselines are matched against the hardware-level device telemetry of globally recognized digital tracking firms and local regulatory media white papers. This ensures that every source component sits legitimately in the open public domain, provides absolute consistency in tracking parent corporate holding structures, and natively supports the normalization of disparate metrics into absolute hours of focused human attention.")
    st.markdown("#### **Q: THE INDEX LISTS ENTERPRISE SUBSCRIPTION SYSTEMS LIKE SENSOR TOWER AND COMSCORE MOBILE METRIX—HOW IS THIS DATA LEGITIMATELY ACCESSED AND DEPLOYED WITHOUT A PAYWALL SUBSCRIPTION?**")
    st.markdown("To be entirely clear: ESHAP does not maintain an enterprise terminal contract with Comscore or Sensor Tower, and our open-source methodology explicitly rejects data hidden behind corporate paywalls. Instead, we utilize a reverse-engineering loop built on public-domain telemetry disclosures. Sensor Tower, data.ai, and Comscore Mobile Metrix frequently release exhaustive public data sets, white papers, market intelligence briefs, regulatory antitrust filings, and quarterly macroeconomic charts. Furthermore, public regulatory audits from sovereign media bodies natively ingest and list these exact hardware-level application session counts and time-spent parameters within their free, open-source documentation. ECSAI intercepts these distributed public reports, extracts the specific country-level application session lengths and active monthly user metrics, and applies a localized territory footprint weight. We are not paying for proprietary access to their systems; we are systematically doing the architectural work of gathering, normalizing, and blending their publicly disclosed secondary datasets into a unified human daily clock.")
    st.markdown("#### **Q: HOW DO YOU BLEND THE VARIOUS INPUTS - GLASS DATA, CENSUS, DIARIES - INTO ONE SMOOTH INDEX FOR EACH COUNTRY, CUTTING ACROSS DEMOS BASED ONLY ON PUBLICLY AVAILABLE DATA?**")
    st.markdown("To blend these completely disparate public inputs into a single, seamless cross-screen index for each territory, our model runs a three-step mathematical normalization loop that forces apples-and-oranges data into a strict, logic-enforced daily time budget. Because we use free, un-siloed data scattered across corporate and government reports, our system treats each country as a closed market sponge where total population and total available hours are hard constants.")
    st.markdown("Here is the exact step-by-step math mechanics of how the index blends glass data, census records, and consumer diaries into a single smooth number for each demographic cohort:")
    
    st.markdown(
        "* **Census Denominator Lock (The Total Volume Ceiling)**\n\n"
        "  The entire model is anchored on the local state census registry (such as INSEE, Destatis, ISTAT, or the U.S. Census Bureau). The index takes the total population headcount for the territory, filters for the P13+ universe. It then establishes a Total Available Awake Hours Budget per month (assuming a standardized 16-hour active day). This number is our absolute ceiling. It represents the total size of the market sponge. No matter how many apps or TV channels claim massive usage, the combined monthly hours in our index can never exceed this hard, census-backed population budget."
    )
    
    st.markdown(
        "* **Normalizing Metrics into 'Absolute Attention Hours'**\n\n"
        "  Next, our model takes the fragmented public data points and converts them into a singular currency: Millions of Absolute Attention Hours per Month. Blending the Glass and Feed Data: Traditional linear TV currencies (like Médiamétrie or BARB) publish reach and 'Time Spent Viewing' (TSV) per day. The model takes the average daily TSV for a specific cohort, multiplies it by the demographic population weight from the census, and scales it to 30 days to find total linear hours. Big Tech investor filings and regulatory white papers present usage in 'Daily Active Users' (DAUs) or 'Monthly Active Users' (MAUs) paired with global or regional average session lengths. The model intercepts these ratios, applies the local territory footprint weight, and multiplies active users by daily active minutes to extract total digital hours. We take the stated number of users per digital platforms, apportion them by region/populations, then using diaries, surveys, public reports, and other regional research data, the model assigns pro rata usage hours per day in those regions."
    )
    st.markdown("#### **Q: THE ZERO-SUM SQUEEZE AND DIARY DE-DUPLICATION**")
    if os.path.exists("ecsai_flow.png"): 
        st.image("ecsai_flow.png", caption="ESHAP Cross-Screen Attention Index Production Workflow Map", use_container_width=True)
    else:
        st.info("💡 *[Placeholder for ecsai_flow.png: Baseline Ingestion, Squeeze Dynamics, and capacity Ceiling Workflow Map]*")
        
    st.markdown("This zero-sum squeeze is where the smooth, cross-screen blending actually happens. If we simply added the television hours to the digital hours, the market sponge would explode past the census ceiling due to concurrent multi-screening—a consumer scrolling on TikTok while the television plays a broadcast in the background. Our index model applies localized duplication coefficients derived from GWI Consumer Diaries and verified attention panels. These diaries track the exact percentage of a cohort that multi-screens daily (e.g., 77% of Gen Z in France).")
    st.markdown("The model uses this percentage to calculate a duplication discount factor. It treats human attention as a finite zero-sum resource: if the eye is looking at a smartphone screen, that fraction of time is physically subtracted from the traditional television glass volume. The digital hours (which require active, focused scrolling on a handheld device) are treated as hard, primary attention blocks. The background television glass hours are programmatically squeezed down until the entire multi-screen overlap is flattened and the duplication is erased. This prioritized single-screen eye focus is a primary reason background audio is not covered in this index.")
    st.markdown("#### **Q: DOESN'T BLENDING 'SOFT' SURVEY RECALL WITH 'HARD' DEVICE TELEMETRY CORRUPT THE DATA FOUNDATION?**")
    st.markdown("The index operates on a strict Separation of Powers. We use a Sovereign Boundary Model where the hard quantitative ceilings are locked down entirely by currency-grade, hard telemetry logs (Nielsen, BARB, Médiamétrie, Comscore). The index does not ask consumers how many hours they watched; it uses hard regulatory telemetry to establish total volume. Behavioral data from GWI Consumer Diaries is introduced strictly as a coefficient matrix to calculate the mathematical overlap when two devices are running in the same room. We use behavioral data solely to map the friction points where those macro volumes intersect. Legacy currencies rely on passive boxes in empty rooms, counting a television playing to an empty sofa as a hit. We use behavioral data to verify human presence and device co-activity, injecting human reality back into blind hardware metrics.")
    st.markdown("#### **Q: ISN'T IT AN 'EQUIVALENCY FALLACY' TO TREAT A SMALL MOBILE SCREEN THE SAME AS A 75-INCH LIVING ROOM TV?**")
    st.markdown("The legacy definition of \"premium attention\" is a self-serving myth designed to protect high television CPMs. Screen size does not equal cognitive impact. A living room television screen frequently functions as ambient, household background noise. Conversely, a smartphone screen requires active physical interaction-holding, scrolling, unmuting-to maintain the media stream. This index does not flatten attention; it democratizes conscious eye-hours. Our Attention Index (ECSAI, pronounced EE-say) strips away the unearned premium of the living room glass, exposing how mobile feeds capture high-intensity, active physical engagement while traditional TVs increasingly serve as expensive domestic wallpaper. If the eye is on the phone screen, that fraction of time is physically subtracted from the television volume, regardless of how large the TV glass is.")
    st.markdown("#### **Q: IF A MEDIA BUYER CANNOT USE THIS HIGH-LEVEL DASHBOARD TO EXECUTE AN AD PLACEMENT ON A DSP, ISN'T THE DATA TOO COARSE FOR REAL-WORLD BUYING?**")
    st.markdown("To criticize ECSAI for not executing programmatic ad trades is to mistake a compass for a shovel. This app is a macroeconomic strategy engine, not a trading desk. It is built specifically for the C-suite and Chief Marketing Officers to audit structural enterprise asset risk. Media buyers measure individual twigs; CEOs use this index to see that their entire forest is on fire. If your enterprise allocates 60% of its budget to a legacy channel that commands only 15% of your target workforce demographic's finite daily time budget, that is an enterprise failure. This scale is built to align multi-million-dollar corporate capital allocations with human reality, not to execute a local programmatic trade.")
    st.write("---")
    st.markdown("<p style='font-size: 0.92rem; font-weight: bold; line-height: 1.5;'>Take The ECSAI for a test drive! Let us know what you think at info@eshap.tv.<br><br>And, please, don't forget to take some time to enjoy your day!<br><br>ESHAP</p>", unsafe_allow_html=True)
with tab4:
    sub_method, sub_source = st.tabs(["Methodology Blueprint", "Sourcing Matrix"])
    is_global_view = (market_choice == "Global Overview")
    token_dict = {
        "United States": "us", "France": "fr", "United Kingdom": "uk", 
        "Italy": "it", "Germany": "de", "Spain": "sp", "Brazil": "br", "Mexico": "mx",
        "Canada": "can", "India": "in", "Japan": "jp", "South Korea": "sk",
        "Denmark": "den", "Sweden": "swe", "Norway": "nor", "Finland": "fin",
        "Slovakia": "sv", "Slovenia": "sle", "Croatia": "cro", "Bulgaria": "bg",
        "Romania": "ro", "Moldova": "mol", "Czech Republic": "cr"
    }
    f_token = "us" if is_global_view else token_dict.get(market_choice, "us")
    
    with sub_method:
        st.markdown(f"### METHODOLOGY: CARTOGRAPHER'S BLUEPRINT ({flag_icon} {market_choice.upper()})")
        if not is_global_view:
            w_dict = {
                "United States": ("64.2%", "35.8%"), "France": ("65.1%", "34.9%"), "United Kingdom": ("63.8%", "36.2%"), 
                "Italy": ("59.8%", "40.2%"), "Germany": ("61.5%", "38.5%"), "Spain": ("62.0%", "38.0%"), 
                "Brazil": ("68.5%", "31.5%"), "Mexico": ("71.0%", "29.0%"), "Canada": ("66.4%", "33.6%"),
                "India": ("74.1%", "25.9%"), "Japan": ("54.3%", "45.7%"), "South Korea": ("58.9%", "41.1%"),
                "Denmark": ("61.0%", "39.0%"), "Sweden": ("60.5%", "39.5%"), "Norway": ("61.2%", "38.8%"),
                "Finland": ("59.1%", "40.9%"), "Slovakia": ("63.4%", "36.6%"), "Slovenia": ("60.8%", "39.2%"),
                "Croatia": ("62.1%", "37.9%"), "Bulgaria": ("58.4%", "41.6%"), "Romania": ("61.7%", "38.3%"),
                "Moldova": ("64.0%", "36.0%"), "Czech Republic": ("62.5%", "37.5%")
            }
            w1, w2 = w_dict.get(market_choice, ("64.2%", "35.8%"))
            st.markdown(f"**Territorial Demographic Weight:** {w1} is &le; 54 / {w2} is &ge; 55")
        
        f_method_name = f"methodology_{f_token}.txt"
        methodology_text = load_text_asset(f_method_name)
        if len(methodology_text.strip()) > 0:
            st.write(methodology_text)
        else: 
            st.info(f"{market_choice} methodology text loading...")
            
# === PASTE THIS UNIFORM DATA SOURCE STRUCTURING ===
    with sub_source:
        st.markdown(f"### DATA SOURCES ({flag_icon} {market_choice.upper()})")
        # Cleans out all overrides completely to call the standard file path directly
        f_source_name = f"sources_{f_token}.txt"
            
        sources_text = load_text_asset(f_source_name)
        if len(sources_text.strip()) > 0:
            st.write(sources_text)
        else: 
            st.info(f"{market_choice} sourcing data loading...")
