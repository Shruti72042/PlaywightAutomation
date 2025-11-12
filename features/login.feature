Feature: Login functionality

  Scenario: Successful login with valid credentials
    Given I launch the application
    When enter valid username and password
    And I click on the login button
   # Then I should see the homepage
