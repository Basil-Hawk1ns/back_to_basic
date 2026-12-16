'''
Given these lists:
front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node', 'Express', 'MongoDB']

Join the two lists and copy the joined list into a variable called full_stack.
Then insert 'Python' and 'SQL' after 'Redux'.
'''





front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node', 'Express', 'MongoDB']
_merge=front_end+back_end

fullstack=_merge.copy()
place=fullstack.index("Redux")
fullstack.insert(place+1,"Python")
fullstack.insert(place+2,"Sql")
print(fullstack)