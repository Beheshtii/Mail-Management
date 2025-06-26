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