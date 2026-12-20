
import os
import shutil

def organize_files(folder_path):

    if not os.path.exists(folder_path):
        print("Folder does not exist!")
        return

    for filename in os.listdir(folder_path):

        file_path = os.path.join(folder_path, filename)

        if os.path.isfile(file_path):

            extension = os.path.splitext(filename)[1].lower()

            if extension in [".jpg", ".jpeg", ".png", ".gif"]:
                folder_name = "Images"

            elif extension in [".pdf", ".docx", ".txt", ".pptx"]:
                folder_name = "Documents"

            elif extension in [".mp4", ".mkv", ".avi"]:
                folder_name = "Videos"

            elif extension in [".mp3", ".wav"]:
                folder_name = "Audio"

            elif extension in [".zip", ".rar"]:
                folder_name = "Archives"

            else:
                folder_name = "Others"

            destination_folder = os.path.join(
                folder_path, folder_name
            )

            os.makedirs(destination_folder, exist_ok=True)

            destination = os.path.join(
                destination_folder, filename
            )

            # Avoid overwriting identical filenames
            name, ext = os.path.splitext(filename)
            count = 1

            while os.path.exists(destination):
                new_name = f"{name}_{count}{ext}"
                destination = os.path.join(
                    destination_folder, new_name
                )
                count += 1

            shutil.move(file_path, destination)

            print(filename, "moved to", folder_name)

    print("\nFile organization completed!")


# Main program
print("AUTOMATIC FILE ORGANIZER")

folder_path = input("Enter folder path: ")

organize_files(folder_path)
