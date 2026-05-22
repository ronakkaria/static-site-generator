import os
import shutil

def mirror_dir_contents(src_dir, target_dir):
    if os.path.exists(target_dir):
        shutil.rmtree(target_dir)

    os.mkdir(target_dir)

    for item in os.listdir(src_dir):
        path = os.path.join(src_dir, item)
        if os.path.isfile(path):
            shutil.copy(path, target_dir)

        else:
            mirror_dir_contents(path, os.path.join(target_dir, item))



def main():
     mirror_dir_contents('static', 'public')

if __name__ == "__main__":
    main()
