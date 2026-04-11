Feature: Finance, Health, and Transport Services
  As a citizen managing government obligations
  I want to track taxes, health insurance, and vehicle records
  So that I stay compliant with national regulations

  Scenario: Viewing outstanding tax dues
    Given I have an unpaid "Property Tax"
    When I visit the "Finance" section
    Then I should see a warning about my {{ total_amount }} debt
    And I should see the specific tax item with its due date

  Scenario: Verifying health insurance coverage
    Given I am a salaried worker
    When I check my "Health Insurance Status"
    Then I should see an "Active" status from "CNAS"
    And I should see my policy number

  Scenario: Managing registered vehicles
    Given I own a vehicle "Renault Symbol"
    When I navigate to "My Vehicles"
    Then I should see the plate number and registration status
    And I should be notified if the insurance sticker is about to expire
