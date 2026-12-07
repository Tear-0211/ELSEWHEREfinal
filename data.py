
import csv #这边导入了两个python自带的模块，专门读取和处理csv的文件
import os #用来处理文件和文件夹的路径，就不用每次手动输入文件地址了

# 获取当前项目文件夹的位置
position = os.path.dirname(os.path.abspath(__file__)) #__file__表示当前python文件的位置，os.什么什么是获取这个文件的完整绝对路径
                    #os.path.就是获取这个为文件所在文件夹
# CSV文件的位置
csv_position = os.path.join(position, "dialogues.csv")
choices_position = os.path.join(position, "choices.csv")
        #就是拼接两个路径的意思

def load(): #创建读取剧情的函数
    scenes = [] #把读取到的每一行创建为一个列表而保存，这样就可以利用二维列表的知识通过位置提取
            #读取模式，指定文件编码，避免中文读取出错
    with open(csv_position, "r", encoding="utf-8-sig", newline="") as file: #这块利用了file相关知识
        reader = csv.reader(file) #创建csv的读取器，按，分割创建列表的
        next(reader) #跳过第一行没用的标题
        #将每行形成字列表放入主列表中
        for row in reader:
            while len(row) < 10:#如果没有第九列就是正常剧情                
                row.append("")
            scenes.append(row)
    return scenes


def load_choices(): #创建读取选择数据的函数
    choices = [] #保存所有选择 #这是一个二维列表呀， 一行一个小列表
    #读取选择CSV文件
    with open(choices_position, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file) #创建CSV读取器 #读出来的默认字符串
        next(reader) #跳过第一行标题
        #将每一行选择数据放入列表
        for row in reader:
            row[3] = int(row[3]) #将Next转换为整数
            choices.append(row)
    return choices

def get_choices(choices, action): #根据Action寻找对应的选项
    result = [] #保存找到的选项
    for choice in choices:
        if choice[0] == action: #检查当前选项的Action是否匹配
            result.append(choice) #如果匹配，就添加到结果列表
    return result


#这个也利用了之前课件出现的知识_main_,我这边像创建一个测试data的load是否成功的函数，但是不想把dataimport别的地方的时候莫名其妙打印
if __name__ == "__main__":
    scenes = load()
    choices = load_choices()
    print("load成功")
    print("剧情总行数：", len(scenes))
    print("第一行剧情：", scenes[0])
    print("选择总数：", len(choices))
    print("第一个选择：", choices[0])
    talk_choices = get_choices(choices, "choice_talk")
    print("choice_talk的选项数量：", len(talk_choices))
    print("choice_talk的全部选项：", talk_choices)

#--探索物品数据--
# (物品名称, 点击区域, 中文描述, 英文描述)

explore_data = {
    "lobby_explore": [
        ("钥匙柜",(40, 195, 175, 115),"柜子里挂着几把钥匙，其中一个挂钩却是空的。","There are several keys in the cabinet, but one hook is empty."),
        ("挂钟",(275, 220, 55, 100),"挂钟的指针停在了凌晨 3:17。","The clock has stopped at 3:17 AM."),
        ( "登记簿",(280, 300, 220, 90),"登记簿上依然只有六个名字。","There are still only six names in the guest register."),
        ("花",(580, 295, 105, 140),"花朵已经有些枯萎了。","The flowers seem to have begun to wither."),
        ("沙发",(805, 355, 185, 145), "一张有些陈旧的沙发，看起来已经使用了很多年。","An old sofa that seems to have been here for many years.")
    ],
    "guest_room_explore": [
        ("床头灯", (65, 145, 155, 175),"床头灯还亮着。灯罩内侧有一圈浅浅的焦痕，像是长时间没有关过。", "The bedside lamp is still on. A faint scorch mark circles the inside of its shade, as if it has been left burning for a long time."),
        ("旧照片",(195, 105, 125, 135),"照片里是酒店大堂，拍摄角度和旧照片几乎相同。只是这张照片里，前台旁边似乎多站着一个人。","The photograph shows the hotel lobby from almost the same angle as the old one. But in this picture, someone seems to be standing beside the reception desk."),
        ("房卡",(590, 300, 190, 145),"房卡上没有房间号码，只有一个被磨得模糊的数字：06。", "There is no room number on the key card, only a worn, blurred number: 06."),
        ("电话", (835, 325, 155, 155),"电话线没有接入墙壁。听筒里却传来很轻的呼吸声。", "The telephone is not connected to the wall. Yet a faint breathing sound comes from the receiver."),
        ("窗帘", (340, 35, 240, 215), "窗帘后面没有窗户，只有一面冰冷的墙。", "There is no window behind the curtains, only a cold wall.")
    ]
}

endings = {
    "end_lost1": ("LOST", "The Hotel Remains"),
    "end_lost2": ("LOST", "The Hotel Remains"),
    "end_lost3": ("LOST", "The Hotel Remains"),
    "end_lost4": ("LOST", "The Hotel Remains"),
    "end_lost5": ("LOST", "The Hotel Remains"),
    "end_lost6": ("LOST", "The Hotel Remains"),
    "end_lost7": ("LOST", "The Hotel Remains"),
    "end_true1": ("ELSEWHERE", "The Memories Remain"),
    "end_true2": ("THE END", "Nothing Remains"),
    "end_sacrifice1": ("THE SACRIFICE", "The Chosen One"),
    "end_sacrifice2": ("THE VACANCY", "Someone Was Left Behind")
}

hint = "Click to return to menu"



#bgm_data = {
    #"menu": [],
    #"main": [],
   # "chase": [],
   # "rule": [(104, 116), (276, 322), 491]
#}
# 音效对应的剧情 Index
sound_data = {
    "bell": [15, 67, 123, 274, 347, 391, 428],
    "door": [19, 79, 152, 166, 168, 276, 335, 336, 422, 424, 427, 500, 502, 618, 619, 628, 656, 657, 681],
    "footsteps": [52, 151, 162, 185, 191, 208, 214, 364, 409, 414, 417, 452, 458, 481, 484, 489, 494, 501, 625, 654, 659, 682, 688, 693],
    "jumpscare": [396, 398, 415, 416, 488, 567, 599, 636,646, 664, 692],
    "paper": [ 5, 7, 60, 64, 76, 104, 118, 128, 224, 231, 233, 247, 260, 378, 442, 507, 517,525, 565, 582, 586, 588, 591, 609, 615, 621]}
