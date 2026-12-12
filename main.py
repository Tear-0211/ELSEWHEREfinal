
import tkinter as tk #导入tkinter 别名
from tkinter import messagebox
import function
import data
import json
import os

class Game:
    def __init__(self):
        self.window = tk.Tk() #创建主窗口和标题
        self.window.title("ELSEWHERE") #title（）是窗口对象方法
        self.window.geometry("1100x650") #geometry()是用来设置窗口的初始高度和宽度的
        self.window.minsize(500, 300)#minisize（）用来控制窗口最小尺寸的

        self.game_width = 1000 #这边设置画面基础尺寸，注意是画面非窗口
        self.game_height = 563

        self.canvas = tk.Canvas(
            self.window,
            width=self.game_width,
            height=self.game_height,
            bg="black",
            highlightthickness=0
        ) #默认下就是canvas会有一圈高亮，我们要去除它
        self.canvas.pack(fill="both", expand=True) #bind绑定内置事件名称，就是表示窗口变化大小，这里没有（）的原因是把函数交给bind事件发生再调用
        self.canvas.bind("<Configure>", self.resize) #涉及布局管理器， geometrymanager 如grid控制行列，place指定坐标放置， pack按空间顺序
        #fill=both表示水平方向和垂直方向都填充可用空间， expand表有额外空间时候填充
        self.x=0
        self.y=0
        self.scale=1
        self.choice_buttons = {}
        self.chase = False
        self.chase_success = None
        self.clicks = 0
        self.countdown= None
        self.countdown_count = None
        self.vote = None
        self.show_run= False
        self.update()#游戏开始先执行一次，变化需要更新，如对话框切换文字，人物移动，追逐战中检查点击

   
    def resize(self, event): #窗口大小变化时调用
        if event.widget == self.canvas: #event.widget指这次变化是哪个控件触发的，如果是canvas的变化
            window_width = self.canvas.winfo_width()#winfo_width是tk内置方法，获取控件当前的宽度
            window_height = self.canvas.winfo_height()

            w = window_width / self.game_width #这边计算缩放比例
            h = window_height / self.game_height
        
            scale = min(w, h) #因为可以调整宽高，我们要防止canvas超出window， 这边取最小值呀
            new_width = int(self.game_width * scale)
            new_height = int(self.game_height * scale) #缩放之后的宽度
            
            x = (window_width - new_width) // 2 #这边计算游戏canvas位置，也就是坐标
            y = (window_height - new_height) // 2 #应该就是游戏画面要留出多少空白的地方
            self.x=x
            self.y=y
            self.scale=scale

            if current_page=="menu":
                show_menu()
            elif current_page in ("game", "explore"):
                current_scene(redraw=True)#调整窗口大小，触发resize，重新计算scale，xy 检查index是否存在，调用current_scene
            elif current_page in ("save", "load"):
                function.show_save_load(self, current_page)
            elif current_page == "end":
                function.show_end(self, self.ending) #重新刷新显示end
            elif current_page == "setting":
                function.show_setting(self)

    def resize_value(self, value): #根据当前缩放比例调整尺寸,value是要缩放的原始数值
        return value * self.scale
    def resize_position(self, x, y): #根据缩放比例调整画面坐标
        new_x = self.x + x * self.scale #x*scale 是画面中的坐标，但是画面也会偏移，需要加上画面的水平偏移量
        new_y = self.y + y * self.scale
        return new_x, new_y

   
    def update(self): #游戏主循环
        #负责游戏运行过程的持续更新
        self.window.after(16, self.update) #等待指定毫秒数就执行指定的函数，相当于循环更新

    def run(self): #启动游戏
        self.window.mainloop() #启动窗口运行， mainloop（）是tk核心方法之一，就是让保持运行


# 创建游戏实例
game = Game()
function.init_bgm(game)
scenes = data.load() #读取csv剧情
current_index = 0 #当前剧情行数
current_page = "menu" #记录当前显示的是主菜单还是游戏
menu_buttons = {} #储存主菜单按钮
choices = data.load_choices()#获得choices二维列表

# 保存游戏进度
def save_game(s): #传入存档位置编号          #获取文件夹路径              #获取绝对路径         #当前python文件的位置
    save_position = os.path.join(os.path.dirname(os.path.abspath(__file__)), "saves")
    os.makedirs(save_position, exist_ok=True)  #告诉python创建在哪个位置 #如果文件夹存在不报错
    save_file = os.path.join(save_position, "save" + str(s) + ".json") #确定存档文件具体名称和路径
    save_data = {"current_index": current_index} #这里传入index即可，方便
    # 写入JSON文件
    with open(save_file, "w", encoding="utf-8") as file: #打开文件，路径，写入模式，编码，暂时命名
        json.dump(save_data, file, ensure_ascii=False, indent=4) #字典转换成json格式，并且写入文件

# 读取游戏进度
def load_game(s): #获取了存档编号
    global current_index
    #下一步获取文件的具体路径地址，提取里面存入的index信息
    save_position = os.path.join(os.path.dirname(os.path.abspath(__file__)), "saves")
    save_file = os.path.join(save_position, "save" + str(s) + ".json")
    # 读取JSON文件
    try:
        with open(save_file, "r", encoding="utf-8") as file:
            save_data = json.load(file)
    except (OSError, ValueError, RecursionError):
        messagebox.showerror("读档失败", "无法读取这个存档，文件可能丢失或损坏。")
        return False

    index = save_data.get("current_index") if isinstance(save_data, dict) else None
    if type(index) is not int or not 0 <= index < len(scenes):
        messagebox.showerror("读档失败", "存档中的剧情位置缺失或无效。")
        return False
    current_index = index
    return True

def stop_timers():
    if game.countdown is not None:
        game.window.after_cancel(game.countdown)
        game.countdown = None
    if game.vote is not None:
        game.window.after_cancel(game.vote)
        game.vote = None
    game.countdown_count = None
    game.show_run = False


def show_run_choice():
    game.vote = None
    if current_page == "game" and scenes[current_index][9] == "choice_vote":
        game.show_run = True
        function.show_run_choice(game)


def finish_countdown(index):
    global current_index
    game.chase = False
    game.clicks = 0
    game.canvas.delete("chase")
    current_index = index
    current_scene()


def countdown(count, fail, success=None):

    game.countdown = None
    game.countdown_count = count
    game.chase_success = success
    game.canvas.delete("countdown")
    # 追逐战中，如果点击次数达到12，就成功
    if success != None and game.clicks >= 12:
        finish_countdown(success)
        return
    # 倒计时结束，失败
    if count == 0:
        finish_countdown(fail)
        return

    show_countdown(count)
    game.countdown = game.window.after(1000, countdown, count - 1, fail, success)


def show_countdown(count):
    x, y = game.resize_position(500, 80)
    game.canvas.create_text(x, y,text=str(count),fill="#B00000",font=("Unifont", int(28 * game.scale)),tags="countdown")


def chase(target):
    game.canvas.delete("chase")
    x, y = game.resize_position(500, 280)
    game.canvas.create_text(x, y,text="|" * game.clicks + f"  {game.clicks}/{target}",fill="#B00000",font=("Unifont", int(24 * game.scale)),tags="chase")


def current_scene(redraw=False):
    global button_items ,current_page
    if not redraw:
        stop_timers()
        game.choice_buttons.clear()
    scene, bg, character, name, chinese, english, route, box, next,action = scenes[current_index] #获取当前行剧情数据
    if route == "explore" and bg in data.explore_data:
        current_page = "explore"   #这样就可以自动进入探索画面了
        if not redraw:
            game.explore_text = (name, chinese, english, box)
        function.show_explore(game, bg, redraw)
        function.show_dialogue(game, *game.explore_text, explore=True)
    else:        
        current_page = "game"        
        button_items = function.show_game(game, bg, character, name, chinese, english, box)
        #如果当前剧情需要操作
        actions = ["choice_letter","choice_outside","choice_talk","choice_rest","choice_rule01","choice_rule10","choice_rule12","choice_vote","choice_escape","choice_true", "choice_chase7", "choice_chase10"]
        if action in actions:
            current_choices = data.get_choices(choices, action) #通过action找到具体choice们
            function.show_choices(game, current_choices)#再显示choice即可

            if action == "choice_vote":
                if not redraw:
                    game.vote = game.window.after(3000, show_run_choice)
                elif game.show_run:
                    function.show_run_choice(game)
            if action == "choice_escape" and not redraw:
                countdown(4,650)
            if action == "choice_chase7" and not redraw:
                game.chase = True
                game.clicks = 0
                chase(12)
                countdown(4,682,215)
            elif action == "choice_chase10" and not redraw:
                game.chase = True
                game.clicks = 0
                chase(12)
                countdown(4,688,416)
            if redraw:
                if game.chase:
                    chase(12)
                if game.countdown_count is not None:
                    show_countdown(game.countdown_count)
    function.update_bgm(game, current_page, current_index)



def next_scene(event):
    global current_index, current_page
    next_value = scenes[current_index][8] #获取一下next和action
    action = scenes[current_index][9]
    if action =="explore_lobby":
        current_index=543
    elif action == "explore_room":
        current_index=552    
    elif action !="":
        return
    elif next_value == "":
        current_index += 1 #直接跳转到下一个画面
    elif next_value.startswith("end_"): #用string的方法
        current_page = "end"
        function.update_bgm(game, current_page, current_index)
        function.show_end(game, next_value)
        return
    else:
        current_index = int(next_value) #是数字就跳转
    current_scene()


def finish_explore():
    global current_index, current_page
    if current_page != "explore":
        return
    if scenes[current_index][1] == "lobby_explore":
        current_index = 549 #先播放大堂探索收尾，再由 Next 返回主线
    elif scenes[current_index][1] == "guest_room_explore":
        current_index = 155
    current_page = "game"
    current_scene()


def click_buttons(event):
    global current_page,current_index

    if game.chase:        
        game.clicks += 1
        if game.clicks >= 12:
            finish_countdown(game.chase_success)
        else:
            chase(12)
        return
    
    current_items = game.canvas.find_withtag("current") #这是tkintercanvas自带的一个方法，current特殊标签
    if current_page == "menu":
        for id, item in button_items.items():     #表示鼠标当前位置下面的canvas对象 的项目编号
            if item in current_items:   #这个字典id对应的项目编号，指的是项目编号所在的东西在鼠标下
                if id == 1:
                    start_game()
                elif id == 2:
                    game.save_return = "menu"
                    current_page = "load"    
                    function.show_save_load(game, "load")
                elif id == 3:
                    current_page = "setting"
                    function.show_setting(game)
                elif id == 4:
                    game.window.destroy() #关闭游戏
                return
    elif current_page == "game":
        for id, item in button_items.items():            
            if item in current_items:                
                stop_timers()
                if id == 1:                    
                    game.save_return = "game"
                    current_page = "save"    
                    function.show_save_load(game, "save")                 
                elif id == 2:                    
                    game.save_return = "game"
                    current_page = "load"    
                    function.show_save_load(game, "load")            
                elif id == 5:                    
                    current_page = "help"    
                    function.show_help(game)               
                elif id == 6:                    
                    back_menu()                
                return
        for item in current_items: #获取鼠标点击位置对应的canvasid
            if item in game.choice_buttons:
                current_index = game.choice_buttons[item]
                current_scene()
                return
        next_scene(event)
    elif current_page in ("save", "load") and function.hit_area(game, game.save_back, event):
        if game.save_return == "menu":
            back_menu()
        else:
            current_scene()
    elif current_page == "save":
        for s, item in game.saves.items():
            if function.hit_area(game, item, event):
                save_game(s)            
                current_page = "game"            
                current_scene()            
                return
    elif current_page == "load":
        for s, item in game.saves.items():
            if function.hit_area(game, item, event):
                if s in game.empty_slots:
                    messagebox.showinfo("读取存档", "这个存档槽是空的。")
                    return
                if not load_game(s):
                    return
                current_page = "game"            
                current_scene()  #显示读取后的剧情            
                return
    elif current_page == "explore":
        items = data.explore_data[scenes[current_index][1]] #读取场景图片的名称
        for name, item in reversed(list(game.explore_items.items())): #重叠时保留原来上层物品的优先级
            if function.hit_area(game, item, event):
                for item_name, position, chinese, english in items: #解包元组里的详细信息
                    if name == item_name:
                        game.canvas.delete("e")
                        game.explore_text = (name, chinese, english, 1)
                        function.show_dialogue(game, *game.explore_text, explore=True)
                        game.explore_clicked[name] = True #记录这个物品已经被点击
                        if len(game.explore_clicked) == len(game.explore_items) and game.timer== False:                        
                            game.timer = True                        
                            game.window.after(1800, finish_explore) #1.8秒后自动返回主线
                        return
    elif current_page == "help": #这样就是任意点击就返回比较方便
        current_page = "game"
        current_scene() #重新显示当前正在显示的剧情场景
    elif current_page == "setting":
        back_menu()
    elif current_page == "end":
        back_menu()

def show_menu():
    global button_items    
    button_items = function.show_menu(game)
    function.update_bgm(game, current_page, current_index)


def start_game():
    global current_page, current_index
    current_page = "game" #切换到游戏界面
    current_index = 0 #从第一段剧情开始
    current_scene()

def back_menu():
    global current_page
    current_page = "menu"  # 把当前页面切换成主菜单
    show_menu()             # 显示主菜单背景和按钮


game.canvas.bind("<Button-1>", click_buttons) #绑定鼠标左键
game.window.after(100, show_menu) #窗口初始化之后再显示布局
game.run()


