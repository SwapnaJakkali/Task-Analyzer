async function analyze(){
    const raw = document.getElementById('bulk').value;
    let data = [];
    try {
        data = JSON.parse(raw);
    } catch(e){
        alert('Invalid JSON');
        return;
    }
    const res = await fetch('http://127.0.0.1:8000/api/tasks/analyze/', {
        method: 'POST',
        headers: {'Content-Type':'application/json'},
        body: JSON.stringify(data)
    });
    const out = await res.json();
    document.getElementById('output').innerText = JSON.stringify(out, null, 2);
}
