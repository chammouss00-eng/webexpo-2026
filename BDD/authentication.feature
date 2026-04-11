Feature: User Authentication
  As a citizen of Algeria
  I want to be able to register and login to the DziD platform
  So that I can access government services securely

  Scenario: Successful registration with a valid NIN
    Given I am on the registration page
    When I enter a valid NIN "199005200101001"
    And I enter a valid email "new_citizen@dzid.dz"
    And I enter a strong password
    And I click "Register"
    Then I should be redirected to the login page
    And I should see a success message

  Scenario: Successful login
    Given I have a registered account "test@dzid.dz"
    When I enter my email "test@dzid.dz"
    And I enter my password "password123"
    And I click "Login"
    Then I should be redirected to my dashboard
    And I should see my digital ID card

  Scenario: Logout from platform
    Given I am logged in
    When I click the logout icon in the navigation bar
    Then my session should be terminated
    And I should be redirected back to the login page
