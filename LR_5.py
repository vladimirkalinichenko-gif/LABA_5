import re


big_list = [
    {1: "AB12!@"}, {2: "XY34#$"}, {3: "XX58^&"}, {4: "DE80*("}, {5: "DF90(+"},
    {6: "CD15?!"}, {7: "YZ37=/"}, {8: "ZZ57-_"}, {9: "DE81<>[]"}, {10: "DF91;:"},
    {11: "LM24@#"}, {12: "NO35$%"}, {13: "PQ46^&"}, {14: "RS57*("}, {15: "TU68)+"},
    {16: "LM25?!"}, {17: "NO36=/"}, {18: "PQ47~_"}, {19: "RS58<>[]"}, {20: "TU69:;"},
    {21: "WB13@#"}, {22: "XC24$%"}, {23: "YD35^&"}, {24: "ZE46*("}, {25: "AF57)+"},
    {26: "WB14?!"}, {27: "XC25=/"}, {28: "YD36~_"}, {29: "ZE47<>[]"}, {30: "AF58:;"},
    {31: "KB12@#"}, {32: "LC22$%"}, {33: "MD32^&"}, {34: "NE42*("}, {35: "OF52)+"},
    {36: "KB13?!"}, {37: "LC23=/"}, {38: "MD33~_"}, {39: "NE43<>[]"}, {40: "OF53:;"},
    {41: "SB97@#"}, {42: "TC86$%"}, {43: "UD75^&"}, {44: "VE64*("}, {45: "WF53)+"},
    {46: "SB96?!"}, {47: "TC85=/"}, {48: "UD74~_"}, {49: "VE63<>[]"}, {50: "WF52:;"}
]


small_list = [
    {101: "AB12#$"},
    {102: "XY34!?"},
    {103: "ZZ56-="},
    {104: "BC78!@"},
    {105: "DF90%^"},
    {106: "QQ99!!"},
    {107: "WW88@@"},
    {108: "EE77##"},
    {109: "RR66$$"},
    {110: "TT55%%"}
]

def clean(data_list):
    pattern = re.compile(r'[^a-zA-Zа-яА-Я0-9]')
    for item in data_list:
        for key, value in item.items():
            if isinstance(value, str):
                cleaned = pattern.sub('', value)
                item[key] = cleaned.upper()
    return data_list

big_list = clean(big_list)
small_list = clean(small_list)

print(big_list)
print(small_list)
import difflib

def levenshtein(s1, s2):
    return int((1 - difflib.SequenceMatcher(None, s1, s2).ratio()) * max(len(s1), len(s2)))

# группируем большой список по префиксам
grouped_big = {}
for item in big_list:
    # берем первое значение в словаре
    val = str(list(item.values())[0])
    prefix = val[:2]
    if prefix not in grouped_big:
        grouped_big[prefix] = []
    grouped_big[prefix].append(item)
res = []
for small_item in small_list:
    # берем значение из маленького списка
    small_val = str(list(small_item.values())[0])
    small_prefix = small_val[:2]
    # сначала ищем только в нужной группе по префиксу
    if small_prefix in grouped_big:
        for big_item in grouped_big[small_prefix]:
            big_val = str(list(big_item.values())[0])
            if abs(len(small_val) - len(big_val)) < 2:
                if levenshtein(small_val, big_val) < 2:
                    # соединяем ключ из большого списка со значением из маленького
                    big_key = list(big_item.keys())[0]
                    res.append((big_key, small_val))
print("id из большого списка похожих значений на значения из маленького ")
for pair in res:
    print(f"{pair[0]} <> {pair[1]}")