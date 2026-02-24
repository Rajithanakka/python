import time
import threading

def opr1(num):
    print("multiplication of number:")
    for nums in num:
     time.sleep(0.2)
     print("square:", nums*nums)

def opr2(num):
    print("multiplication of number:")
    for nums in num:
     time.sleep(7.5)
     print("cube:", nums *nums* nums)

initial_time=time.time()
x=[1,2,3,4,5]

t1=threading.Thread(target=opr1, args=(x,))
t2=threading. Thread(target=opr2, args=(x,))

t1.start()
t2.start()

t1.join()
t2.join()

print("time taken", time.time()-initial_time)