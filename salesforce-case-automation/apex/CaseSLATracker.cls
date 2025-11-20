public class CaseSLATracker {
    // Apex-like class to demonstrate SLA logic (for Salesforce Platform)
    public static void checkSLA(List<Case> cases) {
        for (Case c : cases) {
            if (c.SLA_Due__c != null && c.SLA_Due__c < System.now()) {
                c.Status = 'Escalated';
                // Add escalation logic (notifications / owner reassignment)
            }
        }
    }
}
