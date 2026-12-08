# Python 3.10 이상 / VS Code에서 실행 / tkinter는 파이썬에 기본 포함 (pip 설치 불필요)
import tkinter as tk #GUI 제작에 필요한 tkinter를 tk라는 이름으로 불러온다.
from tkinter import messagebox #경고 및 안내창을 띄우기 위해 messagebox를 불러온다.
                               #상수 및 리스트 선언 
MAX_TASKS = 10 #할 일의 최대 등록 개수를 10개로 제한한다.
MAX_LENGTH = 20 #할 일의 최대 글자 수를 20자로 제한한다.
tasks = [] #할 일의 내용을 저장할 빈 리스트를 만든다.
done = [] #각 할 일의 완료 여부를 저장할 빈 리스트를 만든다
          #압력 문자열 정리
def clean_text(text): #입력 문자열 앞뒤 공백을 제거하는 함수를 정의한다.
    return text.strip() # clean_text : 문자열의 앞뒤 공백을 제거하여 반환한다.
                        # 할 일 추가 기능 
def add_task(): # 입력 조건을 검사하고 할 일을 추가하는 함수를 정의한다.
    text = clean_text(entry.get()) #add_task : 입력 창의 내용을 가져와 앞뒤 공백을 제거한다. 
    if text == "": #add_task :입력한 내용이 비어 있는지 확인한다.
        messagebox.showwarning("경고", "할 일을 입력하세요.") #add_task : 할 일을 입력하라는 경고창을 띄운다.
        return #add_task : 빈 항목이 추가되지 않도록 함수를 종료한다.
    if len(text) > MAX_LENGTH: #add_task : 입력한 내용이 20자를 초과하는지 확인한다.
        messagebox.showinfo("알림", f"할 일은 {MAX_LENGTH}자 이내로 입력하세요.") #add_task : 최대 20자까지 입력하라는 안내창을 띄운다.
        return #add_task : 글자수를 초과한 항목의 추가를 중단한다.
    if len(tasks) >= MAX_TASKS: #add_task : 등록된 할 일이 10개 이상인지 확인한다.
        messagebox.showinfo("알림", f"할 일은 최대 {MAX_TASKS}개까지 가능합니다.") #add_task : 최대 10개까지 등록 가능하다는 알림창을 띄운다.
        return #add_task : 최대 개수를 초과하지 않도록 함수를 종료한다.
    if text in tasks: #add_task : 같은 내용의 할 일이 이미 있는지 확인한다.
        messagebox.showinfo("알림", "이미 같은 할 일이 있습니다.") #add_task : 중복된 할 일이 있다는 안내창을 띄운다.
        return #add_task : 중복 항목이 추가되지 않도록 함수를 종료한다.
    tasks.append(text) #add_task : 새 할 일 리스트 끝에 추가한다.
    done.append(False) #add_task : 새 항목의 완료 상태를 False로 저장한다.
    entry.delete(0, tk.END) #add_task : 다음 입력을 위해 입력창의 내용을 모두 지운다.
    refresh_list() #add_task : 변경된 목록과 상태 정보를 갱신한다.
                #완료 상태 전환 가능
def toggle_done(): #선택한 할 일의 완료 여부를 전환하는 함수를 정의한다.
    selected = listbox.curselection() #toggle_done : 목록에서 선택한 항목의 인덱스를 가져온다.
    if not selected: #toggle_done : 선택한 항목이 없는지 확인한다. 
        messagebox.showwarning("경고", "완료할 항목을 선택하세요.") #toggle_done : 완료할 항목을 선택하라는 경고창을 띄운다.
        return #toggle_done : 선택된 항목이 없으므로 함수를 종료한다.
    index = selected[0] #toggle_done : 첫 번째 선택 항목의 인덱스를 저장한다. 
    done[index] = not done[index] #toggle_done : 완료는 미완료로, 미완료는 완료로 바꾼다.
    refresh_list() #toggle_done : 변경된 완료 상태와 통계를 갱신한다.
                 #선택 항목 삭제 기능   
def delete_task(): #선택한 할 일을 삭제하는 함수를 정의한다. 
    selected = listbox.curselection() #delete_task : 선택한 항목의 인덱스를 가져온다.
    if not selected: #delete_task : 선택한 항목이 없는지 확인한다.
        messagebox.showwarning("경고", "삭제할 항목을 선택하세요.") #delete_task : 삭제할 항목을 선택하라는 경고창을 띄운다.
        return #delete_task : 선택된 항목이 없으므로 함수를 종료한다.
    index = selected[0] #delete_task : 첫 번째 선택 항목의 인덱스를 저장한다.
    del tasks[index] #delete_task : 해당 인덱스의 할 일을 삭제한다.
    del done[index] #delete_task : 같은 인덱스의 완료 상태도  삭제한다. 
    refresh_list() #delete_task : 삭제 후 목록과 상태 정보를 갱신한다. 
                #완료 항목 일괄 삭제 기능 
def clear_done(): #완료된 할 일을 모두 삭제하는 함수를 정의한다. 
    i = len(tasks) - 1 #clear_done : 인덱스가 밀리지 않도록 마지막 위치부터 시작한다. 
    while i >= 0: #clear_done : 인덱스가 0 이상인 동안 반복한다. 
        if done[i]: #clear_done :해당 항목이 완료 상태인지 확인한다. 
            del tasks[i] #clear_done :완료된 할 일의 내용을 삭제한다. 
            del done[i] #clear_done : 해당 할 일의 완료 상태도 삭제한다. 
        i -= 1 #clear_done : 인덱스를 1 감소 시켜 이전 항목으로 이동한다. 
    refresh_list() #clear_done : 삭제 후 남은 목록과 통계를 갱신한다. 
                #완료 항목 개수 계산
def count_done(): #완료된 항목의 개수를 구하는 함수를 정의한다. 
    return done.count(True) #count_done : True 개수를 세어 반환한다. 
                            #미완료 항목 개수 계산
def count_pending(): #미완료 항목의 개수를 구하는 함수를 정의한다. 
    return len(tasks) - count_done() #count_pending : 전체 개수에서 완료 개수를 빼서 반환한다.
                                     #목록 및 상태 정보 갱신.
def refresh_list(): #목록과 상태 정보를 갱신하는 함수를 정의한다. 
    listbox.delete(0, tk.END) #refresh_list : 목록을 다시 표시하기 위해 기존 내용을 모두 지운다. 
    done_count = count_done() #refresh_list : 완료된 항목의 개수를 구한다. 
    for i, task in enumerate(tasks): #refresh_list : 각 할 일의 인덱스와 내요을 순서대로 가져온다. 
        mark = "[v]" if done[i] else "[ ]" #refresh_list : 완료는 [V],  미완료는 [ ]로 표시한다. 
        listbox.insert(tk.END, f"{mark} {task}") #refresh_list : 완료 표시와 할 일 내용을 목록 끝에 추가한다. 
    rate = done_count / len(tasks) * 100 if tasks else 0 #refresh_list : 완료 개수를 전체 개수로 나누어 백분율을 구하고 빈 목록은 0으로 처리한다. 
    status.config(text=f"전체 {len(tasks)}개 / 완료 {done_count}개 / 미완료 {count_pending()}개 / 달성률 {rate:.0f}%") #refresh_list : 전체 완료, 미완료 개수와 달성률을 표시하며 달성률은 소수점 없이 출력한다. 
                    #GUI 화면 구성 
root = tk.Tk() # 프로그램의 기본 실행 창을 생성한다. 
root.title("할 일 관리 프로그램") #실행 창의 제목을 '할 일 관리 프로그램'으로 설정한다.
root.geometry("380x440") #창의 크기를 가로 380, 세로 440 픽셀로 설정한다. 
                        #제목 레이블 구성 
title_label = tk.Label(root, text="할 일 목록", font=("맑은 고딕", 14, "bold")) #할 일 목록 제목을 맑은 고딕 14포인트, 굵은 글씨로 생성한다. 
title_label.pack(pady=8) #제목을 배치하고 위아래 각각 8픽셀의 여백을 둔다.
                         #할 일 입력창 구성
entry = tk.Entry(root, width=30, font=("맑은 고딕", 11)) #폭 30자, 맑은 고딕 11포인트의 한 줄 입력창을 생성한다. 
entry.pack(pady=4) #입력창을 배치하고 위아래 각각 4픽셀의 여백을 둔다. 
entry.bind("<Return>", lambda event: add_task()) #입력창에서 Enter 키를 누르면 add_task 함수를 실행한다. 
                  #버튼 배치 구성 
button_frame = tk.Frame(root) #버튼들을 한 곳에 배치하기 위한 프레임을 생성한다. 
button_frame.pack(pady=4) #버튼 프레임을 배치하고 위아래 각각 4픽셀의 여백을 둔다. 
tk.Button(button_frame, text="추가", width=8, command=add_task).grid(row=0, column=0, padx=3) #폭 8자의 '추가' 버튼을 0행 0열에 배치하고 좌우 3픽셀의 여백을 둔다. 클릭시 add_task 함수를 실행한다.
tk.Button(button_frame, text="완료 표시", width=8, command=toggle_done).grid(row=0, column=1, padx=3) #폭 8자의 '완료 표시' 버튼을 0행 1열에 배치하고 좌우 3픽셀의 여백을 둔다. 클릭시 toggle_done 함수를 실행한다.
tk.Button(button_frame, text="삭제", width=8, command=delete_task).grid(row=0, column=2, padx=3) #폭 8자의 '삭제' 버튼을 0행 2열에 배치하고 좌우 3픽셀의 여백을 둔다. 클릭시 delete_task 함수를 실행한다.
tk.Button(button_frame, text="완료 항목 지우기", width=18, command=clear_done).grid(row=1, column=0, columnspan=3, pady=4) #폭 19자의 '완료 항목 지우기' 버튼을 1행 0열부터 3열에 걸쳐 배치하고 위아래 4픽셀의 여백을 둔다. 클릭시 clear_done 함수를 실행한다.
         #할 일 목록 표시 영역 구성
listbox = tk.Listbox(root, width=40, height=12, font=("맑은 고딕", 11)) #폭 40자, 높이 12줄, 맑은 고딕 11포인트의 목록 상자를 생성한다.
listbox.pack(pady=6) #목록 상자를 배치하고 위아래 각각 6픽셀의 여백을 둔다. 
                     #상태 정보 표시 영역 구성
status = tk.Label(root, text="", font=("맑은 고딕", 10)) #맑은 고딕 10포인트의 상태 레이블을 생성하고 초기 내용은 비워둔다.
status.pack(pady=4) #상태 레이블을 배치하고 위아래 각각 4픽셀의 여백을 둔다. 
                #화면 초기화 및 프로그램 실행
refresh_list() #refresh_list를 호출하여 초기 목록과 상태 정보를 표시한다. 
root.mainloop() #창을 닫을 때까지 프로그램을 유지하며 사용자가 이벤트를 처리한다. 