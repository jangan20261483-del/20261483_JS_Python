from tkinter import *  # 창이나 메뉴를 만드는 Tkinter 기능을 가져온다.

window = Tk()  # 프로그램의 기본 창을 만든다.

mainMenu = Menu(window)           # 창에 붙일 메뉴바를 만든다.
window.config(menu=mainMenu)       # 만든 메뉴바를 실제 창에 붙인다.

fileMenu = Menu(mainMenu)          # '파일'을 눌렀을 때 펼쳐질 하위 메뉴를 만든다.
mainMenu.add_cascade(label="파일", menu=fileMenu)  # 메뉴바에 '파일'을 표시하고 하위 메뉴를 연결한다.

fileMenu.add_command(label="열기")  # 하위 메뉴에 '열기' 항목을 추가한다.
fileMenu.add_separator()           # '열기'와 '종료' 사이에 구분선을 넣는다.
fileMenu.add_command(label="종료")  # 하위 메뉴에 '종료' 항목을 추가한다.

window.mainloop()  # 창을 띄운 상태에서 클릭 같은 입력을 계속 기다린다.

from tkinter import *               # 창과 메뉴를 만드는 기능을 가져온다.
from tkinter import messagebox      # 팝업을 띄우는 기능을 가져온다.


## 함수 선언 부분 ##
def func_open():
    # '열기'를 누르면 제목과 안내 문구가 있는 팝업을 띄운다.
    messagebox.showinfo("메뉴선택", "열기 메뉴를 선택함")


def func_exit():
    window.quit()     
    window.destroy()  



window = Tk() 
mainMenu = Menu(window)       
window.config(menu=mainMenu)  

fileMenu = Menu(mainMenu)  
mainMenu.add_cascade(label="파일", menu=fileMenu) 

fileMenu.add_command(label="열기", command=func_open) 
fileMenu.add_separator() 
fileMenu.add_command(label="종료", command=func_exit)  


viewMenu = Menu(mainMenu)
mainMenu.add_cascade(label="보기", menu=viewMenu)
viewMenu.add_command(label="축소")
viewMenu.add_command(label="확대")


homeMenu = Menu(mainMenu)
mainMenu.add_cascade(label="홈", menu=homeMenu)
homeMenu.add_command(label="저장")
homeMenu.add_command(label="선택")
homeMenu.add_command(label="찾기")

window.mainloop() 






from tkinter.filedialog import askopenfilename


def fun_open():
    filepath = askopenfilename(
        title = "git 이미지 로드", filetypes = [("git 이미지", "*.git")]
    )
    tk_img = PhotoImage(filepath)

    image_label.config(image=tk_img)

    image_label.image = tk_img

    window = Tk()
    window.title("git 뷰어")








from pathlib import Path
from tkinter import *
from tkinter.filedialog import askopenfilename


def fun_open():
    
    filepath = askopenfilename(
        title="GIF 이미지 열기",
        initialdir=str(Path(__file__).resolve().parent),
        filetypes=[("GIF 이미지", "*.gif")]
    )

    if not filepath:
        return


    tk_img = PhotoImage(file=filepath)
    image_label.config(image=tk_img)
    image_label.image = tk_img


window = Tk()
window.title("GIF 뷰어")

mainMenu = Menu(window)
window.config(menu=mainMenu)

fileMenu = Menu(mainMenu, tearoff=0)
mainMenu.add_cascade(label="파일", menu=fileMenu)
fileMenu.add_command(label="열기", command=fun_open)
fileMenu.add_separator()
fileMenu.add_command(label="종료", command=window.destroy)


image_label = Label(window)
image_label.pack(expand=True)

window.mainloop()