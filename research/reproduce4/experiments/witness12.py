exec(open('experiments/rows12.py').read().split('\nfor y in [')[0])
exec('def solve'+open('experiments/shift11.py').read().split('def solve')[1].split('\nfor n,x,y,z')[0])
solve((50+(100<<256)+(155<<512))*(1+(1<<64)),73,73)
