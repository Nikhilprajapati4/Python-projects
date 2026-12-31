
import streamlit as st
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="File & Folder Manager",
    page_icon="📁",
    layout="wide"
)

st.title("📁 File & Folder Manager")
st.caption("Create, explore, rename and delete folders.")

# Select directory
st.subheader("📂 Select Directory")

directory = st.text_input(
    "Enter the folder path",
    value="D:\\"
)

# Remove quotation marks if user pastes a quoted path
directory = directory.strip().strip('"')
base_path = Path(directory)

if not base_path.exists() or not base_path.is_dir():
    st.error("Invalid folder path. Please enter a valid directory.")
    st.stop()

st.success(f"Selected directory: {base_path}")

# Display copyable parent path
st.write("**Current directory path (click copy icon):**")
st.code(str(base_path), language="text")

# Tabs
tab1, tab2, tab3 = st.tabs([
    "📁 Create Folder",
    "📃 List & Modify",
    "📄 Create File"
])


# --------------------------------------------------
# CREATE FOLDER
# --------------------------------------------------

with tab1:

    st.subheader("Create a New Folder")

    folder_name = st.text_input(
        "Enter new folder name",
        key="create_folder"
    )

    if st.button("Create Folder", key="create_btn"):

        if not folder_name.strip():
            st.warning("Please enter a folder name.")

        else:
            new_folder = base_path / folder_name.strip()

            try:
                new_folder.mkdir()
                st.success("Folder created successfully!")
                st.write("Folder path:")
                st.code(str(new_folder), language="text")

            except FileExistsError:
                st.error("This folder already exists.")

            except OSError as e:
                st.error(f"Error: {e}")


# --------------------------------------------------
# LIST AND MODIFY FOLDERS
# --------------------------------------------------

with tab2:

    st.subheader("Folders in Selected Directory")

    try:
        folders = sorted(
            [item for item in base_path.iterdir() if item.is_dir()],
            key=lambda x: x.name.lower()
        )

        if not folders:
            st.info("No folders found in this directory.")

        else:
            st.write(f"Total folders: **{len(folders)}**")

            for index, folder in enumerate(folders):

                with st.expander(f"📁 {folder.name}"):

                    st.write("**Full folder path:**")
                    st.code(str(folder), language="text")

                    st.divider()

                    # Rename folder
                    st.write("**✏️ Rename Folder**")

                    new_name = st.text_input(
                        "New folder name",
                        value=folder.name,
                        key=f"rename_{index}"
                    )

                    if st.button(
                        "Rename",
                        key=f"rename_btn_{index}"
                    ):

                        if not new_name.strip():
                            st.warning("Enter a valid folder name.")

                        elif new_name.strip() in [".", ".."] or any(
                            char in new_name for char in '<>:"/\\|?*'
                        ):
                            st.error("Invalid folder name.")

                        else:
                            new_path = base_path / new_name.strip()

                            if new_path.exists():
                                st.error("A folder or file with this name already exists.")

                            else:
                                try:
                                    folder.rename(new_path)
                                    st.success("Folder renamed successfully!")
                                    st.code(str(new_path), language="text")
                                    st.rerun()

                                except OSError as e:
                                    st.error(f"Error: {e}")

                    st.divider()

                    # Delete folder
                    st.write("**🗑️ Delete Folder**")

                    confirm = st.checkbox(
                        f"I confirm deletion of {folder.name}",
                        key=f"confirm_{index}"
                    )

                    if st.button(
                        "Delete Folder",
                        key=f"delete_{index}",
                        type="secondary"
                    ):

                        if confirm:
                            try:
                                folder.rmdir()
                                st.success("Empty folder deleted successfully!")
                                st.rerun()

                            except OSError:
                                st.error(
                                    "Folder is not empty or cannot be deleted. "
                                    "This operation only deletes empty folders."
                                )
                        else:
                            st.warning("Please confirm before deleting.")


    except PermissionError:
        st.error("You don't have permission to access this directory.")


# --------------------------------------------------
# CREATE FILE
# --------------------------------------------------

with tab3:

    st.subheader("Create a File")

    file_name = st.text_input("Enter file name")

    content = st.text_area("Enter file content")

    if st.button("Create File"):

        if not file_name.strip():
            st.warning("Please enter a file name.")

        elif Path(file_name).name != file_name or file_name in [".", ".."]:
            st.error("Enter only a file name, not a path.")

        else:
            file_path = base_path / file_name

            try:
                with file_path.open("x", encoding="utf-8") as file:
                    file.write(content)

                st.success("File created successfully!")
                st.write("File path:")
                st.code(str(file_path), language="text")

            except FileExistsError:
                st.error("A file with this name already exists.")

            except OSError as e:
                st.error(f"Error: {e}")


# Footer
st.divider()
st.caption("File & Folder Manager | Built with Python and Streamlit")
