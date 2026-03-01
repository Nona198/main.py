def story_one(number, time_measure, mode_transportation, adjective, adjective2, noun, color, part_of_body, verb, number2, noun2, noun3, noun4, part_of_body2, adjective3, silly_word,):
    print (f""" It was about {number} {time_measure} ago when I arrived at _ hospital in a 
          {mode_transportation}. The hospital is a/an 
          {adjective} place, there are a lot of {adjective} {noun} here. 
          There are nurses here who have {color} {part_of_body }. 
          If someone wants to come into my room I told them that they
           have to {verb} first. I’ve decorated my room with {number2} 
          {noun2}. Today I talked to a doctor and they were wearing a
           {noun3} on their {part_of_body2 }. I heard that all 
          doctors {verb} {noun4} every day for breakfast. The most 
          { adjective3} thing about being in the hospital is the 
          {silly_word } {noun} """)
    

story_number = int(input("chose story "))
if story_number == 1:
    number = input("Enter a  number: ")
    time_measure = input("Enter a time measure: ")
    mode_transportation = input("Enter transportation: ")
    adjective = input("Enter an adjective: ")
    adjective2 = input("Enter another adjective: ")
    noun = input("Enter a noun: ")
    color = input("Enter a color: ")
    part_of_body = input("Enter part of body: ")
    verb = input("Enter verb: ")
    number2 = input("Enter another number: ")
    noun2 = input("Enter another noun: ")
    noun3 = input("Entor another noun: ")
    noun4 = input("Enter another noun: ")
    part_of_body2 = input("Enter another body part: ")
    adjective3 = input("Entor third adjective: ")
    silly_word = input("Enter silly word: ")
    story_one(number, time_measure, mode_transportation, adjective, adjective2, noun, color, part_of_body, verb, number2, noun2, noun3, noun4, part_of_body2, adjective3, silly_word)