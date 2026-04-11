Feature: Digital Identity and Administrative Documents
  As a verified citizen
  I want to access my official documents and ID card digitally
  So that I can verify my identity without physical paperwork

  Scenario: Viewing Digital ID Card
    Given I am logged in
    When I view the dashboard
    Then I should see my name, NIN, and a verified badge
    And I should see a QR code for mobile authentication

  Scenario: Viewing list of issued documents
    Given I am on the "Administrative Documents" page
    Then I should see my "Residence Certificate" and "Family Certificate"
    And I should see the issued and expiration dates for each

  Scenario: Downloading an official document
    Given I view the details of a "Residence Certificate"
    When I click "Download Digital Copy (PDF)"
    Then I should receive a secure PDF file containing my information
    And the document should contain an authentication QR code
