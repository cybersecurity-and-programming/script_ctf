<?php
    if (isset($_FILES['upload'])) {
        $file = $_FILES['upload'];
        $file_ext = "zip";
        $file_name = bin2hex(random_bytes(16)) . '.' . $file_ext;
        $file_path = 'uploads/' . $file_name;
        if (move_uploaded_file($file['tmp_name'], $file_path)) {
            echo 'File uploaded successfully.';
        } else {
            echo 'Error uploading file.';
        }
    }
?>
<!DOCTYPE html>
<html>
    <body>
        <form action="index.php" method="post" enctype="multipart/form-data">
            <input type="file" name="upload" id="file">
            <input type="submit" value="Upload Image" name="submit">
        </form>
    </body>
</html>
