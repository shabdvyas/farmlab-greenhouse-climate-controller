import math
def simulate(setpoint=24.0,hours=48):
    temp,integral,prev,energy,in_band=18.0,0.0,18.0,0.0,0
    rows=[]
    for step in range(hours*6):  # 10-minute steps
        t=step/6; outside=16+7*math.sin(2*math.pi*(t-9)/24)
        solar=max(0,2.2*math.sin(math.pi*((t%24)-6)/12)) if 6<=t%24<=18 else 0
        err=setpoint-temp; integral=max(-8,min(8,integral+err/6))
        deriv=(temp-prev)*6; prev=temp
        output=max(0,min(1,0.55*err+0.12*integral-0.08*deriv))  # heater 0..1
        vent=0.35 if temp>setpoint+1.5 else 0.0
        temp+=((outside-temp)*0.18+solar+output*3.2-vent*(temp-outside))/6
        energy+=output*12/6  # 12 kW heater
        in_band+=abs(temp-setpoint)<=1.5
        if step%36==0: rows.append((t,outside,temp,output))
    return rows,energy,in_band/(hours*6)*100
if __name__=="__main__":
    rows,energy,band=simulate()
    for t,out,temp,heat in rows: print(f"t={t:4.0f}h outside {out:5.1f}C inside {temp:5.1f}C heater {heat*100:3.0f}%")
    print(f"Heater energy 48h: {energy:.0f} kWh; time within +/-1.5C of setpoint: {band:.0f}%")
