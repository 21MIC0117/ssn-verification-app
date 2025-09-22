
document.getElementById('verifyForm').addEventListener('submit', function(e) {
    e.preventDefault();
    const name = document.getElementById('name').value;
    const ssn = document.getElementById('ssn').value;

    fetch('/verify', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({name: name, ssn: ssn})
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById('result').textContent = data.message;
    });
});
