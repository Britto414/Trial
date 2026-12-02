from gradebook import parse_line, grade, passing
import gradebook.grading
from gradebook.parsing import PASS_MARK
import gradebook.parsing as gp

records = [parse_line("alice:92"), parse_line("bob:55")]
for name, score in records:
    print(name, score, grade(score))
print("Passed:", passing(records))
print("Pass mark:", PASS_MARK)
print("Alias value:", gp.PASS_MARK)
print("Module grade:", gradebook.grading.grade(70))
print("Package imported successfully")
print("Avoid naming files after standard modules")
print("Run with: python run.py")
print("Done")
print("Keep package files together")
print("Use imports to reuse code")
print("Simple gradebook demo")
print("End of assignment")
