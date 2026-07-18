document.addEventListener('DOMContentLoaded', function () {
    const toggle = document.getElementById('sidebarToggle');
    const sidebar = document.getElementById('sidebar');
    if (toggle && sidebar) {
        toggle.addEventListener('click', function () {
            sidebar.classList.toggle('show');
        });
    }

    // Delete confirmation via SweetAlert2 for forms with class "confirm-delete-form"
    document.querySelectorAll('.confirm-delete-btn').forEach(function (btn) {
        btn.addEventListener('click', function (e) {
            e.preventDefault();
            const form = btn.closest('form');
            Swal.fire({
                title: "Ishonchingiz komilmi?",
                text: "Bu amalni orqaga qaytarib bo'lmaydi!",
                icon: 'warning',
                showCancelButton: true,
                confirmButtonText: "Ha, o'chirish",
                cancelButtonText: 'Bekor qilish',
                confirmButtonColor: '#dc3545',
            }).then((result) => {
                if (result.isConfirmed) form.submit();
            });
        });
    });

    // Auto-hide alerts
    document.querySelectorAll('.alert').forEach(function (alertEl) {
        setTimeout(function () {
            const alert = bootstrap.Alert.getOrCreateInstance(alertEl);
            if (alert) alert.close();
        }, 5000);
    });
});

// AJAX: bo'lim tanlanganda doktorlar ro'yxatini yangilash (route_form.html da ishlatiladi)
function loadDoctorsForDepartment(deptId, doctorSelectId, url) {
    if (!deptId) return;
    fetch(url + '?department_id=' + deptId)
        .then(res => res.json())
        .then(data => {
            const select = document.getElementById(doctorSelectId);
            select.innerHTML = '<option value="">---------</option>';
            data.forEach(doc => {
                const opt = document.createElement('option');
                opt.value = doc.id;
                opt.textContent = doc.full_name;
                select.appendChild(opt);
            });
        });
}
