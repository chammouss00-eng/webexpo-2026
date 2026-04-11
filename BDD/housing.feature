Feature: Housing Application Tracking
  As a citizen applying for state housing
  I want to track the status of my files (AADL, LPP, etc.)
  So that I am informed about my progress in the queue

  Scenario: Viewing housing application list
    Given I am logged in
    When I navigate to the "Housing" section
    Then I should see a list of my active applications
    And I should see the formula type (e.g., AADL) for each

  Scenario: Checking specific application status
    Given I have an active AADL application
    When I click on the application details
    Then I should see the current status (e.g., "Approved")
    And I should see any official notes from the housing authority
