# 全局变量：存储所有宠物信息的列表
pets_list = []


def pets():
    """主函数：显示菜单并处理用户选择"""
    
    while True:
        print(" ")
        print("-*-*-*-*-*-*-*-*-*-*-*     *-*-*-*-*-*-*-*-*-*-*-")
        print("              Welcome to 「Pets Home」")
        print(" -----------------------------------------------")

        print("Here are some options for u:")
        print("1.add pets")
        print("2.delete pets")
        print("3.interact with pets")
        print("4.show pets status")
        print("5.quit the game\n")

        number = eval(input("Enter the number to get into the module:\n"))
        if number == 1:
            add_pets()
        elif number == 2:
            delete_pets()
        elif number == 3:
            play()
        elif number == 4:
            show()
        elif number == 5:
            break  # 用 break 退出 while 循环
        else:
            print("error")


def add_pets():
    """添加宠物：检查重名后添加到列表"""
    
    name, age = input("Enter the pets'name & age:\n").split()
    
    # 遍历所有宠物，检查是否重名
    for pet in pets_list:
        if pet["name"] == name:
            print("name existed")
            return
    
    # 循环结束未返回，说明没有重名
    print("--------successfully register----------")
    dic = {"name": name, "age": age, "energy": 100, "like": 60}
    pets_list.append(dic)


def delete_pets():
    """删除宠物：根据名字查找并删除"""
    
    # 检查列表是否为空
    if not pets_list:
        print("没有宠物可以删除")
        return
    
    deleteName = input("Enter the name who you want to delete:\n")
    
    # 遍历查找要删除的宠物
    for pet in pets_list:
        if pet["name"] == deleteName:
            pets_list.remove(pet)
            print(f"--------{deleteName} were deleted---------")
            return
    
    # 循环结束未找到
    print(f"未找到名为 {deleteName} 的宠物")


def play():
    """与宠物互动：根据选择增加或减少能量值"""
    
    # 检查是否有宠物
    if not pets_list:
        print("还没有宠物哦～")
        return
    
    playname = input("Enter the pet's name you want to play:\n")
    
    # 遍历查找目标宠物
    for pet in pets_list:
        if pet["name"] == playname:
            print("which interact you wanna do?")
            print("F - Feed: energy +20")
            print("G - Go outside: energy -40")
            print("P - Pat pat: energy +5, like +30")
            interact = input("请输入选项（F/G/P）：")
            
            if interact == "F":
                pet["energy"] += 20
                print("energy+20")
            elif interact == "G":
                pet["energy"] -= 40
                print("energy-40")
            elif interact == "P":
                pet["energy"] += 5
                pet["like"] += 30
                print("energy+5")
                print("like+30")
            else:
                print("输入有误")
            return
    
    # 循环结束未找到
    print("Not found this pet")


def show():
    """查看宠物状态：根据名字显示详细信息"""
    
    # 检查列表是否为空
    if not pets_list:
        print("还没有宠物哦～")
        return
    
    showname = input("Enter the pet's name you want to check status:\n")
    
    # 遍历查找目标宠物
    for pet in pets_list:
        if pet["name"] == showname:
            print(f"名字: {pet['name']}, 年龄: {pet['age']}, 能量: {pet['energy']}, 好感度: {pet['like']}")
            return
    
    # 循环结束未找到
    print(f"There's no pet named {showname} here")


# 启动程序
pets()
