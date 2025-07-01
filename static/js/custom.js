function showAlertf() {
    Toastify({
        text: "نامه شما با موفقیت ثبت شد",
        duration: 3000,
        style: {background: "linear-gradient(to right, #00b09b, #96c93d)",},
        close: true,
      gravity: "bottom", // `top` or `bottom`
      position: "left", // `left`, `center` or `right`
        }).showToast();
}

function changeUserStatus(userId){
    $.get('/employee/change-status/?user_id=' + userId).then(
        res => {
            $('#employees').html(res.content)
        }
    )
}

function filterByDepartment(department){
    $.get('/employee/letters/?department=' + department).then(
        res => {
            $('#letters').html(res.content)
        }
    )
}

// function deleteLetter(letterId){
//     console.log(letterId)
//     $.get('/letter/delete/?letter_id=' + letterId).then( res => {
//
//         $('#letters').html(res.content)
//
//         Swal.fire({
//           title: "اعلان",
//           text: res.text,
//           icon: res.icon,
//           confirmButtonText: 'OK',
//         });
//         }
//     )
// }

function deleteLetter(letterId) {
    Swal.fire({
        title: 'آیا مطمئن هستید؟',
        text: "این عمل قابل بازگشت نیست!",
        icon: 'warning',
        showCancelButton: true,
        confirmButtonColor: '#3085d6',
        cancelButtonColor: '#d33',
        confirmButtonText: 'بله، حذف شود!',
        cancelButtonText: 'انصراف'
    }).then((result) => {
        if (result.isConfirmed) {
            $.get('/letter/delete/?letter_id=' + letterId).then(function(res) {
                $('#letters').html(res.content);

                Swal.fire({
                    title: "اعلان",
                    text: res.text,
                    icon: res.icon,
                    confirmButtonText: 'OK',
                });
            }).catch(function(error) {
                Swal.fire({
                    title: "خطا",
                    text: "عملیات حذف انجام نشد",
                    icon: "error"
                });
            });
        }
    });
}

function deleteDepartment(departmentId) {
    Swal.fire({
        title: 'آیا مطمئن هستید؟',
        text: "این عمل قابل بازگشت نیست و بعد از تایید تمام نامه های مربوط به این دپارتمان حذف خواهد شد و کارمندان این دپارتمان به حالت تعلیق در خواهند آمد تا زمانی که دپارتمان جدید برای آنها درنظر گرفته شود",
        icon: 'warning',
        showCancelButton: true,
        confirmButtonColor: '#3085d6',
        cancelButtonColor: '#d33',
        confirmButtonText: 'بله، حذف شود!',
        cancelButtonText: 'انصراف'
    }).then((result) => {
        if (result.isConfirmed) {
            $.get('/department/delete/?department_id=' + departmentId).then(function(res) {
                $('#departments').html(res.content);
                Swal.fire({
                    title: "اعلان",
                    text: res.text,
                    icon: res.icon,
                    confirmButtonText: 'OK',
                });
            }).catch(function(error) {
                Swal.fire({
                    title: "خطا",
                    text: "عملیات حذف انجام نشد",
                    icon: "error"
                });
            });
        }
    });
}