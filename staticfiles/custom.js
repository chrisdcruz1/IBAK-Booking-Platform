// custom.js
jQuery(document).ready(function ($) {
    // Initialize the datepicker
    $('.multidatepicker').datepicker({
        container: 'body',
        multidate: true,              // Allow multiple dates
        format: 'dd-mm-yyyy',         // Format to match the backend
        todayHighlight: true,         // Highlight today's date
        autoclose: false              // Keep open for multiple selection
    }).on('changeDate', function (e) {
        // Convert selected dates to a JSON array format
        var selectedDates = e.dates.map(date =>
            date.toISOString().slice(0, 10) // Format each date as 'yyyy-mm-dd'
        );

        // Update the input field value with the JSON string representation of the array
        $(this).val(JSON.stringify(selectedDates));  // Store the dates as a JSON string
    });
});


