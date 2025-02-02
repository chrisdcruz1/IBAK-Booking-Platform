jQuery(document).ready(function ($) {
    $('.multidatepicker').datepicker({
        container: 'body',
        multidate: true,
        format: 'dd-mm-yyyy',  // Use the desired format for the datepicker
        todayHighlight: true,
        autoclose: false
    }).on('changeDate', function (e) {
        var selectedDates = e.dates.map(date => {
            // Format the date as dd-mm-yyyy
            var day = ('0' + date.getDate()).slice(-2); // Ensure 2-digit day
            var month = ('0' + (date.getMonth() + 1)).slice(-2); // Ensure 2-digit month
            var year = date.getFullYear();
            return `${day}-${month}-${year}`; // Combine into dd-mm-yyyy
        });
        $(this).val(JSON.stringify(selectedDates)); // Store as a JSON string
    });

    // Ensure field is set to an empty array if no dates are selected
    $('.multidatepicker').on('clearDate', function () {
        $(this).val('[]');
    });
});

