/**
 * Ocean View Resort - Main JavaScript
 * Handles client-side interactions for the reservation system.
 */

// Table filter function for dashboard
function filterTable() {
    var input = document.getElementById('tableFilter');
    if (!input) return;
    var filter = input.value.toUpperCase();
    var table = document.getElementById('reservationsTable');
    if (!table) return;
    var tr = table.getElementsByTagName('tr');
    for (var i = 1; i < tr.length; i++) {
        var td = tr[i].getElementsByTagName('td')[1]; // Guest Name column
        if (td) {
            var text = td.textContent || td.innerText;
            tr[i].style.display = text.toUpperCase().indexOf(filter) > -1 ? '' : 'none';
        }
    }
}

// Accordion toggle for Help Center
function toggleAccordion(header) {
    var body = header.nextElementSibling;
    var arrow = header.querySelector('.accordion-arrow');
    if (body.style.display === 'none') {
        body.style.display = 'block';
        if (arrow) arrow.innerHTML = '&#9650;';
    } else {
        body.style.display = 'none';
        if (arrow) arrow.innerHTML = '&#9660;';
    }
}

// Auto-dismiss alerts after 5 seconds
document.addEventListener('DOMContentLoaded', function () {
    var alerts = document.querySelectorAll('.alert-success');
    alerts.forEach(function (alert) {
        setTimeout(function () {
            alert.style.transition = 'opacity 0.5s';
            alert.style.opacity = '0';
            setTimeout(function () { alert.remove(); }, 500);
        }, 5000);
    });
});
