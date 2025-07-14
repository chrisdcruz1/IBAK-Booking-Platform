(function($) {
    $(document).ready(function() {
        function autofillFields() {
            var memberId = $('#id_member').val();
            var associateId = $('#id_associate').val();

            if (memberId) {
                $.get('/admin/memberships/coaching/get_member_info/' + memberId + '/', function(data) {
                    $('#id_first_name').val(data.first_name);
                    $('#id_last_name').val(data.last_name);
                    $('#id_dob').val(data.dob);
                });
            } else if (associateId) {
                $.get('/admin/memberships/coaching/get_associate_info/' + associateId + '/', function(data) {
                    $('#id_first_name').val(data.first_name);
                    $('#id_last_name').val(data.last_name);
                    $('#id_dob').val(data.dob);
                });
            }
        }

        $('#id_member, #id_associate').change(autofillFields);
    });
})(django.jQuery);