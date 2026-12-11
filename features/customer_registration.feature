Feature: Customer Registration

  As a prospective bank customer
  I want to register for online banking
  So that I can access my banking accounts

  Background:
    Given the ParaBank application is available

  Scenario: Successfully register a new customer
    Given I am on the customer registration page
    When I submit valid customer registration details
    Then my customer account should be created successfully
    And I should be able to access the accounts overview
