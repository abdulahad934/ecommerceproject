document.addEventListener('DOMContentLoaded', function () {
    // Increment quantity
    document.querySelectorAll('.plus-cart').forEach(function (button) {
        button.addEventListener('click', function () {
            var prod_id = this.getAttribute('pid');
            fetch('/pluscart?prod_id=' + prod_id)
                .then(response => response.json())
                .then(data => {
                    document.getElementById('quantity' + prod_id).value = data.quantity;
                    // Update total amount and grand total
                    document.querySelector('.card.p-3.shadow-sm .mb-3 span:last-child').innerText = 'Rs. ' + data.total.toFixed(2);
                    document.querySelector('.card.p-3.shadow-sm .d-flex.fw-bold span:last-child').innerText = 'Rs. ' + (data.total + 40).toFixed(2);
                });
        });
    });

    // Decrement quantity
    document.querySelectorAll('.minus-cart').forEach(function (button) {
        button.addEventListener('click', function () {
            var prod_id = this.getAttribute('pid');
            fetch('/minuscart?prod_id=' + prod_id)
                .then(response => response.json())
                .then(data => {
                    document.getElementById('quantity' + prod_id).value = data.quantity;
                    // Update total amount and grand total
                    document.querySelector('.card.p-3.shadow-sm .mb-3 span:last-child').innerText = 'Rs. ' + data.total.toFixed(2);
                    document.querySelector('.card.p-3.shadow-sm .d-flex.fw-bold span:last-child').innerText = 'Rs. ' + (data.total + 40).toFixed(2);
                });
        });
    });

    // Quantity input change event
    document.querySelectorAll('input[id^="quantity"]').forEach(function (input) {
        input.addEventListener('change', function () {
            var prod_id = this.getAttribute('pid');
            var new_quantity = parseInt(this.value);
            if (new_quantity < 1) {
                this.value = 1;
                new_quantity = 1;
            }
            fetch('/updatecart', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': getCookie('csrftoken')
                },
                body: JSON.stringify({ prod_id: prod_id, quantity: new_quantity })
            })
            .then(response => response.json())
            .then(data => {
                document.getElementById('quantity' + prod_id).value = data.quantity;
                document.querySelector('.card.p-3.shadow-sm .mb-3 span:last-child').innerText = 'Rs. ' + data.total.toFixed(2);
                document.querySelector('.card.p-3.shadow-sm .d-flex.fw-bold span:last-child').innerText = 'Rs. ' + (data.total + 40).toFixed(2);
            });
        });
    });

    // Helper function to get CSRF token
    function getCookie(name) {
        let cookieValue = null;
        if (document.cookie && document.cookie !== '') {
            const cookies = document.cookie.split(';');
            for (let i = 0; i < cookies.length; i++) {
                const cookie = cookies[i].trim();
                // Does this cookie string begin with the name we want?
                if (cookie.substring(0, name.length + 1) === (name + '=')) {
                    cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                    break;
                }
            }
        }
        return cookieValue;
    }
});
