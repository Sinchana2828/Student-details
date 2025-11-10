import sys
if len(sys.argv) ==3:
  script_new = sys.argv[0]
  name = sys.srgv[1]
  rollno = sys.argv[2]
  print("User provided input values:")
else:
  script_name = sys.argv[0]
  name = "sinchana"
  rollno = "91"
  print("No input given - using default values:")
print("Script Name:", script_name)
print("Student Name:", name)
print("Roll number:", rollno)
  

  
