exec(open('experiments/degree11.py').read().split('for n in [8,16]')[0])
examine('forward',[real(i,8) for i in range(1<<18)],18,2048)
