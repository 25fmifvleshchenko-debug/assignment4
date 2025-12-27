def merge_guest_lists(*lists):
    new_list=[]
    for list in lists:
        for name in list:
            if name not in new_list:
                new_list.append(name)
    return new_list
instagram=["Катя","Сергій","Вова","Аня"]
Facebook=["Саша","Катя","Аня","Андрій"]
Telegram=["Вова","Сергій","Антон","Андрій"]
print(merge_guest_lists(instagram,Facebook,Telegram))