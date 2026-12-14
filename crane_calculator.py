push_g = float(input(" how much force is applied to the control syringe: "))
pivot_syringe_d = float(input(" what is the distance form the control syringe to the main pivot bolt(mm): "))
pivot_tip = float(input(" what is the distance from the pivot bolt to the end of the lever arm(mm): "))
push_N = (push_g/1000) * 9.81
lever_ratio = pivot_syringe_d/pivot_tip
tip_force = push_N * lever_ratio
max_lift_g = (tip_force/9.81) * 1000
print("your input force is",round(push_N,2),"N","\n"," your maximum lift force is",round(tip_force,2),"N", "\n" ,"whereas your max weight load is", round(max_lift_g, 2),"g",)  