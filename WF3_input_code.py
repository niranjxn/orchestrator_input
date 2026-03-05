import logging
import time
from tests.network.mgmt_protocols.snmp.snmp_base import TestWhenWorkingSNMPAccessOption
 
class TestWhenVerifyingSNMPGetSetWalkGetNextForMibOrGroupThenSucceeds(TestWhenWorkingSNMPAccessOption):
    """
    Test SNMP Get, Set, Walk, GetNext operations for various MIBs/groups.
    """
 
    @classmethod
    def setup_class(cls):
        """Initialize shared test resources."""
        super().setup_class()
    '''
    $$$$$__BEGIN_TEST_METADATA_DECLARATION__$$$$$
    +testcase_id:C52021615
    +title:Verify SNMP Getnext operation on install-date
    $$$$$__END_TEST_METADATA_DECLARATION__$$$$$
    '''
    def test_when_verifying_snmp_getnext_operation_on_install_date_then_returns_next_oid_value(self):
        """
        1. Open SNMP command tool or run via pytest.
        2. GetNext: Use OID for snmpgetnext to fetch next item.
        3. snmp_client.get_next(test_oid)[0]
        Expected: GetNext should succeed and return the next OID + value.
        """
        oid_name = "install-date"
        config = self.retrieve_snmp_data_via_oid_name(oid_name)
        test_oid = config["oid"]
        next_oid = config["next_oid"]
        logging.info(f"Test OID: {test_oid} for {oid_name}, Next OID: {next_oid}")
 
        actual_next_oid = self.snmp_client.get_next(test_oid)[0]
        logging.info(f"GetNext actual next OID: {actual_next_oid}")
        assert actual_next_oid == next_oid, f"GetNext operation on OID-{test_oid} returned incorrect next OID: {actual_next_oid}, expected: {next_oid}"