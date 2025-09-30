all_colors = [
	{"label": 'Red', "sexy": True},
	{"label": 'Pink', "sexy": False},
	{"label": 'Orange', "sexy": True},
	{"label": 'Brown', "sexy": False},
	{"label": 'Pink', "sexy": True},
	{"label": 'Violet', "sexy": True},
	{"label": 'Purple', "sexy": False},
]
def generate_li(z):
    return  "'<li>' "+z["label"]+" '</li>'"
def filter_colors(zsy):
    if zsy["sexy"]==True:
        return zsy
new_list2=list(filter(filter_colors,all_colors))
new_list=list(map(generate_li,new_list2))
print(new_list)
# Your code here

