// custom.js
$(document).ready(function () {
    $('.multidatepicker').datepicker({
        multidate: true,
        format: 'yyyy-mm-dd',
        todayHighlight: true,
        autoclose: false
    }).on('changeDate', function (e) {
        // Format selected dates as a comma-separated string
        var selectedDates = e.dates.map(date => 
            date.toISOString().slice(0, 10) // Format as 'yyyy-mm-dd'
        ).join(',');
        $(this).val(selectedDates); // Update the input value
    });
});