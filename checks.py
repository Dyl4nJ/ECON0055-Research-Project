from model import costs, grid
for name,d,f in [('rounded',.853,.029),('raw',29/34,19/651),('limited coverage',.612*.853,.612*.029),('perfect specificity',.853,0),('default',1,.04)]:
    V,R=costs(d=d,f=f)
    print(name,'costs V,R',V,R,'uniform maintenance k',6/(2*R-V),'limiting recovery k',4/R,'deterrence limit',1.8*R/4)
    if name=='limited coverage':
        for g in (0,2,4):grid(g,h=.1,n=50,d=d,fpr=f)
for g in [0,2,4]:
    z=2**(-g)
    print(g,'audits',4*z*1.8/(4+2*z),8*1.8/(4+2*z))
print('10-paper p8',1.8/(4+5*(10/8)**4))
print('F threshold g4',(8.25/1.8-0.05*(2-1/16))/(2*(.029+.824*.25)-(.029+.824*.05)/16))
print('retained error fractions',.22323/(.22323+5.65041),2.61615/(2.61615+8.96085))
print('reviewer hours per author',1.8*10)
