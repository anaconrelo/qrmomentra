document.addEventListener('DOMContentLoaded', function() {
    const submitbtn = document.getElementById('submit_btn');
    const name = document.getElementById('id_name');

    name.addEventListener('input', function() {
        if (name.value.trim() !== '') {
            submitbtn.classList.remove('disabled');
        } else {
            submitbtn.classList.add('disabled');
        }
    });
})