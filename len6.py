my_list = {
    "1":{"1":"раз","2":"два","3":"три"},
    "2":{"1":"первый","2":"второй","3":"третий"}
}


sel = input(">")

if sel in my_list:
    sel2 = input(">")
    if sel2 in my_list[sel]:
        text = my_list[sel][sel2]
        print(text)