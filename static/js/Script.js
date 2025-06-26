$(document).ready(function () {
    // این کد برای انتخاب چندگانه اون بخش مورد نظر هستش 
    $('#section').select2({
        placeholder: "لطفا انتخاب کنید",
        allowClear: true,
        width: '100%',
        language: "fa",
        dropdownParent: $('.panel-container'),
        dropdownCssClass: 'select2-dropdown-rtl',
        closeOnSelect: false
    }).on('select2:select select2:unselect', function () {
        const selectedItems = $(this).find('option:selected').length;
        const $selection = $(this).siblings('.select2-container').find('.select2-selection--multiple');

        if (selectedItems > 3) {
            $selection.addClass('many-items');
        } else {
            $selection.removeClass('many-items');
        }
    });
});

function togglePassword() {
    const passwordInput = document.getElementById("password");
    const icon = document.getElementById("toggleIcon");

    if (passwordInput.type === "password") {
        passwordInput.type = "text";
        icon.classList.remove("fa-eye");
        icon.classList.add("fa-eye-slash");
    } else {
        passwordInput.type = "password";
        icon.classList.remove("fa-eye-slash");
        icon.classList.add("fa-eye");
    }
}