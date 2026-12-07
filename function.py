#图片的加载和背景显示这一块，也就是普通场景绑定显示，tkinter的canvas可以显示照片
#但是不能直接按照缩放比例调整图片大小，我们这边利用之前学过的pillow知识点处理图片
import os
from PIL import Image, ImageTk, ImageOps #工具箱？
import data
try:
    import pygame
except ImportError:
    pygame = None
        #1-打开调整处理照片2-pilliow图片转换成tkinter可以显示格式#提供图片处理工具裁剪/适配尺寸
# 获取项目文件夹的完整绝对位置
position = os.path.dirname(os.path.abspath(__file__))

# 文件夹
background_position = os.path.join(position, "Materials", "images", "backgrounds") #背景图片
character_position = os.path.join(position, "Materials", "images", "characters") #人物立绘
dialogue_position = os.path.join(position, "Materials", "images", "dialogue")#对话框
menu_position = os.path.join(position, "Materials", "images", "menu")
save_position = os.path.join(position, "saves")
bgm_position = os.path.join(position, "Materials", "audio")

def load_image(image, width, height, game):
    # 根据窗口大小缩放图片
    new_width = int(width * game.scale)#利用了main里的scale比例，对图片缩放
    new_height = int(height * game.scale)
    image = image.resize((new_width, new_height),Image.Resampling.LANCZOS)#调用了pillow的resize就是改变尺寸的，后面是缩放的宽高 #指用什么方法处理像素，这边用高质量的缩放算法
    photo = ImageTk.PhotoImage(image)# #pillow处理完照片需要转换成tkinter能识别的对象
    return photo #保存图片对象，防python回收

def show_background(game, bg,folder=background_position, file_type=".jpg"): #获取game对象，和游戏背景 #目的是输入背景名-找到图片-pillow裁剪-缩放-canvas显示
    game.canvas.delete("all") #tk canvas内置方法delete  增加了默认值，因为想要在help界面调用

    # 如果背景是black，就直接显示黑屏
    if bg == "black": #没有准备黑屏照片。需要多处理一下
        game.canvas.configure(bg="black") #修改canvas本身颜色
        return #黑屏就不需要裁剪什么什么的，直接结束即可

    image_position = os.path.join(folder, bg + file_type) #这边获取图片具体的位置
    image = Image.open(image_position) #调用了pillow的打开图片方法，这样可以对image对象进行处理
    image = ImageOps.fit(image,(game.game_width, game.game_height)) #ImageOps.fit(),保持图片比例，通过适当裁剪让图填满画面，不变形
      # 按照1000×563的比例裁切，避免背景变形 #h后面的其实就是默认值1000，563，在main已经设置
    photo = load_image(image, game.game_width, game.game_height, game)
    game.background_image = photo #保存图片对象，防python回收

    x, y = game.resize_position(0, 0) #获取图片左上角坐标，所以输入原始的（0，0）
    # 显示背景
    game.canvas.configure(bg="black") #底色防止未覆盖的地方
    game.canvas.create_image(x, y,image=photo,anchor="nw")
    #create_image是内置方法，左上角对准

def create_click_area(game, x, y, width, height):#因为我们不仅需要透明的选项区域，后面设置选项按钮还需要
    # 根据窗口大小调整点击区域
    x1, y1 = game.resize_position(x, y)
    x2, y2 = game.resize_position(x + width, y + height)
    # 创建透明的点击区域
    item = game.canvas.create_rectangle(x1, y1, x2, y2,fill="",outline="") #create_rectangle是tk自带的方法，创建矩形并且返回canvas编号
    return item


def hit_area(game, item, event):
    x1, y1, x2, y2 = game.canvas.coords(item)
    return x1 <= event.x <= x2 and y1 <= event.y <= y2


def show_character(game, character):
    if int(character) == -1: #-1就是不显示立绘
        return
    # 根据Character编号找到对应的图片
    if int(character) == 0:
        character_image = "red.png"
    elif int(character) == 1:
        character_image = "purple.png"
    elif int(character) == 2:
        character_image = "line.png"
    elif int(character) == 3:
        character_image = "f1.png"
    elif int(character) == 4:
        character_image = "f2.png"
    elif int(character) == 5:
        character_image = "r.png"
        #拼接获得照片完整的路径
    image_position = os.path.join(character_position, character_image)
    image = Image.open(image_position) #打开人物照片
    #设置一下人物原始显示高度，因为r的立绘有点高，初始高度降低
    if int(character) == 5:
        character_height = 510
    else:
        character_height = 540
    character_width = int(image.width * character_height / image.height)

    # 根据当前窗口大小缩放
    photo = load_image(image, character_width, character_height, game)
    game.character_image = photo # 保存图片对象，防止Python回收

      # 计算人物居中的位置    
    x = (game.game_width - character_width) // 2   
    x, y = game.resize_position(x, 10) #游戏内部逻辑坐标转换成canvas上坐标
    # 显示人物    
    game.canvas.create_image(x, y,image=photo,anchor="nw")


def show_dialogue(game, name, chinese, english, box,explore=False,rule=False):
    if int(box) == 0: #如果是0不显示，1就显示
        return
    if explore:
        tag="e"
    else:
        tag=""

    image_position = os.path.join(dialogue_position, "dialogue_box.png")
    image = Image.open(image_position) #打开对话框图片
    box_width = 940 #设置对话框原始尺寸
    box_height = 160

    photo = load_image(image, box_width, box_height, game)
    game.dialogue_image = photo
    
    x, y = game.resize_position(30, 383)#计算对话框位置
    game.canvas.create_image(x, y,image=photo,anchor="nw",tags=tag) #显示

    name_x, name_y = game.resize_position(60, 405) #基础画面中的位置
    chinese_x, chinese_y = game.resize_position(60, 445)
    english_x, english_y = game.resize_position(60, 485)
                                #位置x,y，内容，颜色，字体，定位点

    if rule:
        chinese_color="#B00000"
        english_color="#B00000"
    else:
        chinese_color="white"
        english_color="#B8B8B8"


    name_item = game.canvas.create_text(name_x, name_y,text=name,fill="white",font=("Unifont", int(16 * game.scale)),anchor="nw",tags=tag) #姓名
    chinese_size = max(1, int(17 * game.scale))
    english_size = max(1, int(16 * game.scale))
    chinese_item = game.canvas.create_text(chinese_x, chinese_y,text=chinese,fill=chinese_color,font=("Unifont", chinese_size),width=int(870 * game.scale),anchor="nw",justify="left",tags=tag)#中文
    english_item = game.canvas.create_text(english_x, english_y,text=english,fill=english_color,font=("Unifont", english_size),width=int(870 * game.scale),anchor="nw",justify="left",tags=tag)#英文

    gap = max(2, int(5 * game.scale))
    top = game.canvas.bbox(name_item)[3] + gap if name else y + gap
    bottom = y + int(box_height * game.scale) - gap
    chinese_top = max(chinese_y, top)
    while chinese or english:
        game.canvas.coords(chinese_item, chinese_x, chinese_top)
        chinese_bottom = game.canvas.bbox(chinese_item)[3] if chinese else top
        english_top = max(english_y, chinese_bottom + gap) if chinese else max(english_y, top)
        game.canvas.coords(english_item, english_x, english_top)
        text_bottom = game.canvas.bbox(english_item)[3] if english else chinese_bottom
        if text_bottom > bottom and english:
            english_top = chinese_bottom + gap if chinese else top
            game.canvas.coords(english_item, english_x, english_top)
            text_bottom = game.canvas.bbox(english_item)[3]
        shift = min(max(0, text_bottom - bottom), chinese_top - top) if chinese else 0
        if shift:
            game.canvas.move(chinese_item, 0, -shift)
            game.canvas.move(english_item, 0, -shift)
        if text_bottom - shift <= bottom or max(chinese_size, english_size) == 1:
            break
        # 只有在对白框装不下时才缩小字号。
        chinese_size = max(1, chinese_size - 1)
        english_size = max(1, english_size - 1)
        game.canvas.itemconfigure(chinese_item, font=("Unifont", chinese_size))
        game.canvas.itemconfigure(english_item, font=("Unifont", english_size))


def show_game(game, bg, character, name, chinese, english, box): #场景统一显示的函数
    show_background(game, bg) #显示背景
    show_character(game, character) #显示人物
    show_dialogue(game, name, chinese, english, box,rule=(bg=="rulebook")) #显示对话框和文字
    return show_button(game, "game")

def show_menu(game):
    game.canvas.delete("all") #删除canvas内容
    image_position = os.path.join(menu_position, "main_menu_base.png") #显示主菜单背景
    image = Image.open(image_position) #用pillow打开照片
    image = ImageOps.fit(image, (game.game_width, game.game_height)) #保持图尺寸，裁剪适应指定尺寸

    photo = load_image(image, game.game_width, game.game_height, game) #这个函数1-根据窗口比例缩放照片2-转换成tkinter可以显示的照片3-返回处理好的照片
    game.menu_background = photo #储存，防止回收
    x, y = game.resize_position(0, 0) #计算实际位置
    game.canvas.create_image(x, y, image=photo, anchor="nw") #显示照片

    return show_button(game, "menu")

def show_button(game, current_page):
    #根据画面决定显示的按钮
    if current_page == "menu":
        buttons = [(1, "new_game.png", 315),(2, "load_game.png", 360),(3, "settings.png", 405),(4, "exit.png", 450)]
    elif current_page == "game":
        buttons = [(1, "save.png", 100),(2, "load.png", 150),(5, "help.png", 200),(6, "menu.png", 250)]

    button_images = [] #储存按钮图
    button_items = {} #储存id对应的canvas内设置的编号

    for id, name, button_y in buttons:
        image_position = os.path.join(menu_position, name)
        image = Image.open(image_position)

        if current_page == "menu":
            button_height = 42
        else:
            button_height = 32
        
        button_width = int(image.width * button_height / image.height)#对按钮尺寸处理
        photo = load_image(image, button_width, button_height, game)
        button_images.append(photo) #储存按钮照片

        if current_page == "menu":
            x = (game.game_width - button_width) // 2 #对按钮位置处理
        else:
            x = game.game_width - button_width - 20
        x, y = game.resize_position(x, button_y)
        item = game.canvas.create_image( x, y, image=photo, anchor="nw", tags=str(id))

        button_items[id] = item #储存编号对应关系

    if current_page == "menu":
        game.menuButtons = button_images #其实就是防止python垃圾回收导致图片丢失
    else: 
        game.gameButtons = button_images
    return button_items


def show_help(game):
    show_background(game, "help_page", menu_position, ".png")

def show_save_load(game, page):
    show_background(game, "save_load", menu_position, ".png")
    game.saves={}
    game.empty_slots = set()
   
    if page == "save":        
        title = "SAVE GAME"    #标题
    else:        
        title = "LOAD GAME"
    title_x, title_y = game.resize_position(500, 65) #根据窗口1大小把原始坐标转换   
    game.canvas.create_text(title_x, title_y, text=title,fill="white", font=("Unifont", int(26 * game.scale)))#字体的大小也要记得缩放
    #这里设置五个存档位置
    saves = [(1, 145, 152, 680),(2, 145, 224, 680),(3, 145, 296, 680),(4, 145, 368, 680),(5, 145, 439, 680)]
    #（存档编号，数字的x坐标，数字和状态的y，状态的x）
    for s, number_x, y, status_x in saves:        
        number_x, number_y = game.resize_position(number_x, y)
        status_x, status_y = game.resize_position(status_x, y)#获得坐标转换后的坐标       
        game.canvas.create_text(number_x, number_y, text="0" + str(s),fill="white", font=("Unifont", int(22 * game.scale))) #显示存档编号，这个是静态量
             #确认存档的文件路径
        # 创建透明的存档按钮区域
        button = create_click_area(game, 100, y - 25, 750, 50)
        game.saves[s] = button
        
        save_file = os.path.join(save_position, "save" + str(s) + ".json")
        if os.path.exists(save_file):  #这里用了python的检查指定路径的文件or文件夹是否存在   
            status = "SAVED"        
        else:            
            status = "EMPTY"        
            game.empty_slots.add(s)
        game.canvas.create_text(status_x, status_y, text=status,fill="#B8B8B8", font=("Unifont", int(17 * game.scale)))

    game.save_back = create_click_area(game, 410, 490, 180, 44)
    x, y = game.resize_position(500, 512)
    game.canvas.create_text(x, y, text="BACK / 返回", fill="#B8B8B8",
                            font=("Unifont", int(17 * game.scale)))


def show_explore(game, bg, redraw=False):
    show_background(game, bg)
    items = data.explore_data[bg]
    game.explore_items = {}
    if not redraw:
        game.explore_clicked = {} #记录玩家点击过的物品    
        game.timer = False #记录倒计时是否已经启动

    for name, position, chinese, english in items:
        x, y, width, height = position
        item = create_click_area(game, x, y, width, height)
        game.explore_items[name] = item #创建透明点击区域，保存对应关系，玩家点击，反过来就可以识别物品



def show_choices(game, choices,deleteall=True,top=None): #传进来的choices是一个二维列表
    if deleteall:
        game.choice_buttons = {}
        game.choice_images = []
    count = len(choices) #初始化选项数据
    #设置选项框大小和间距
    button_width = 650
    button_height = 65
    space = 12

    #计算选项总高度和起始位置
    total_height = count * button_height + (count - 1) * space
    if top==None:
        start_y = (game.game_height - total_height) // 2
    else:
        start_y=top
    button_x = (game.game_width - button_width) // 2 #计算所有选项框共同的x坐标

    #加载对话框图片
    image_position = os.path.join(dialogue_position, "dialogue_box.png")
    image = Image.open(image_position)
    photo = load_image(image, button_width, button_height, game) #窗口比例调整，pillow缩放，tk显示
    game.choice_images.append(photo)

    i = 0
    for choice in choices:
        action, chinese, english, next_value = choice
        #计算当前选项框的位置
        button_y = start_y + i * (button_height + space)
        x, y = game.resize_position(button_x, button_y)
#显示选项框，中文，英文
        button = game.canvas.create_image(x, y, image=photo, anchor="nw")
        chinese_x, chinese_y = game.resize_position(500, button_y + 21)
        chinese_text = game.canvas.create_text(chinese_x, chinese_y, text=chinese, fill="white", font=("Unifont", int(16 * game.scale)), anchor="center", width=int(600 * game.scale))
        english_x, english_y = game.resize_position(500, button_y + 46)
        english_text = game.canvas.create_text(english_x, english_y, text=english, fill="#B8B8B8", font=("Unifont", int(12 * game.scale)), anchor="center", width=int(600 * game.scale))
        #保存选项对应的剧情位置
        game.choice_buttons[button] = next_value #将选项标号于下一个剧情的index绑定
        game.choice_buttons[chinese_text] = next_value
        game.choice_buttons[english_text] = next_value
        i += 1


def show_run_choice(game):
    run_choice = [("choice_vote", "RUN   逃跑", "RUN", 492)]
    show_choices(game, run_choice, False,85)


def show_end(game, ending):
    game.ending = ending
    game.canvas.delete("all")
    game.canvas.config(bg="black")#把画布背景设置成黑色

    title, subtitle = data.endings[ending]

    x, y = game.resize_position(500, 245)
    game.canvas.create_text(x, y,text=title,fill="#E1E1E1",font=("Unifont", int(38 * game.scale)))
    x, y = game.resize_position(500, 305)
    game.canvas.create_text(x, y,text=subtitle,fill="#A0A0A0",font=("Unifont", int(20 * game.scale)))
    x, y = game.resize_position(500, 500)
    game.canvas.create_text(x, y, text=data.hint, fill="#6E6E6E",font=("Unifont", int(14 * game.scale)))






# 初始化音频
def init_bgm(game):
    game.bgm_ready=False #音频系统是否初始化
    game.bgm_name=None #当前正在播放的音乐名
    game.sound_index=None #上一次检查剧情的index
    if pygame!=None:
        try:
            pygame.mixer.init() #mixer是pygame中专门负责音乐和音效播放的模块
            pygame.mixer.set_num_channels(16) #设置音效通道数为16
            game.bgm_ready=True
        except Exception as error:#exception捕捉运行时出现的一般错误，存到变量e
            print("Error:",error)    #打印错误到后台                              #读取mp3文件并加载成pygame可以播放的音乐对象

def play_bgm(game,name):
    if not game.bgm_ready:#检查是否初始化成功
        return 
    if game.bgm_name==name: #如果想播放的和正在播放的冲突
        return
    try:
        if name==None:
            pygame.mixer.music.stop()
        else:
            bgm_file=os.path.join(bgm_position,name+".mp3")
            pygame.mixer.music.load(bgm_file)
            pygame.mixer.music.play(-1)#循环播放
        game.bgm_name=name #当前记录音乐和已经在播放的一不一样
    except Exception as error:
        print("Error:",error)

def play_sound(game,name):
    if not game.bgm_ready: #检查音频系统能不能用
        return
    sound_file=os.path.join(bgm_position,name +".mp3")
    try:
        sound=pygame.mixer.Sound(sound_file)
        sound.play() #pygame.mixer.music负责背景音乐，pygam.mixer.Sound 负责音效
    except Exception as error:
        print("Error:",error)

def update_bgm(game,current_page,current_index):
    if not game.bgm_ready:#未初始化成功就结束函数
        return
    if current_page=="end":
        play_bgm(game,None)
        return
    if current_page=="menu":
        bgm="menu"
    elif game.chase:
        bgm="chase"
    elif 104<= current_index <=116 or 276<=current_index<=322 or current_index==491:
        bgm="rule"
    elif current_page=="game" or current_page=="explore":
        bgm="main"
    else:
        bgm=None
    if bgm != None:
        play_bgm(game,bgm)   
  #检查音效是否需要播放         #检查当前页面是不是游戏页面或者探索 index和上一首一不一样 避免重复播放
    if (current_page=="game" or current_page=="explore") and current_index!=game.sound_index:
        for name, indexes in data.sound_data.items(): #这个音效对应的剧情index
            if current_index in indexes:
                play_sound(game, name)#如果在就播放
        game.sound_index=current_index