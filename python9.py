total_subject=4
original_homework= total_subject
print(f"You have {original_homework} subjects to finish today \n")

homework_complete_count=0
homework_number=1

while homework_number<= total_subject:
    if homework_number==1: next_subject="English"
    elif homework_number==2:next_subject="Urdu"
    elif homework_number==3:next_subject="Math"
    else:next_chores="Chemistry"

    answer=input(f"Have you finished {next_subject} ? (yes/no)")

    if answer=="yes":
        complete_count+=1
        homework_number+=1
        print("Great job! subject completed. ")
    else:
        print("Okay! Finish it and check again")
    print("subject remainings",total_subject-complete_count)
    print()

print("====== ALL HOMEWORK COMPLETED ======")
print("Great work finished your entire checklist today!\n")

print("yahhhh! homework complete. ")
test_value=0
homework_counter=0

while test_value<=0:
    print("This condition never changes so this would run forever ")
    homework_counter+=1
    if homework_counter==3:
        print("stoping here on purpose - a real infinite loop never stops on its own!")
    break
print("\n ======Homework checklist summary======")
print("Homework assigned today : ",original_homework)
print("Homework completed ",complete_count)
print("Homework remaining : ",total_subject-complete_count)
