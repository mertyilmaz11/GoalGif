from PIL import Image, ImageDraw

frames = []
width, height = 300, 250
step_list = [0,20,40,60,80,100,120,140,160,180,200]

for i in step_list:
    img = Image.new("RGB", (width, height), "green")
    draw = ImageDraw.Draw(img)

    draw.rectangle((width - 100, height//2 - 120, width - 10, height//2 - 40), outline="white", width=3)
    draw.ellipse((0+i,230-i,20+i,250-i),"white")

    if i == step_list[-1]:
        draw.text((width // 2 - 50, height // 2), "GOOOOLLL!!!",fill="white",width=15)

    frames.append(img)

frames[0].save("goal.gif",save_all=True,append_images=frames[1:],duration=200,loop=0)


