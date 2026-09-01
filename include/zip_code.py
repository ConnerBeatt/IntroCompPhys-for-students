# Making a zip file for solutions code

def __test__():
    return 1

import os 
import shutil

def poop():
    return 4

solutions_dir = r'C:\Users\conne\phys241\IntroCompPhys-for-students\src\solutions'

lastname = 'Beatty'

def make_tar(x):
    '''Make a tar file of the solutions directory. Where x is the assignment number: (01, 02, etc.)'''

    temp_folder = f"{x:02d}_temp_folder"
    os.makedirs(temp_folder, exist_ok=True)

    src_dir = solutions_dir
    for filename in os.listdir(src_dir):
        if filename.startswith(f"{x:02d}_"):
            shutil.copy2(os.path.join(src_dir, filename), os.path.join(temp_folder, filename))
    
    shutil.make_archive(base_name=f'{lastname}_{x:02d}_solutions', format='tar', root_dir=temp_folder, logger=None)
    shutil.rmtree(temp_folder)

    print(f'{lastname}_{x:02d}_solutions.tar file made')
    return None
