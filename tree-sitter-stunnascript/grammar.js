/**
 * @file StunnaScript grammar for tree-sitter
 * @author Ned Palacios
 * @license MIT
 */

/// <reference types="tree-sitter-cli/dsl" />
// @ts-check

module.exports = grammar({
  name: 'stunnascript',
  extras: $ => [/\s/],
  rules: {
    program: $ => repeat(choice($.variable_declaration, $._expression)),
    variable_declaration: $ => seq(
      'cuh', 
      field('name', $.identifier), 
      '=>', 
      field('value', $._expression)
    ),
    _expression: $ => choice($.identifier, $.string, $.function_call, $.concatenation),
    identifier: $ => /[a-zA-Z_]+/,
    string: $ => /"[^"]*"/,
    function_call: $ => seq(
      field('function_name', $.identifier),
      '(',
      field('argument', $._expression),
      ')',
      'dawg'
    ),
    concatenation: $ => prec.left(1, seq(
      field('left', $._expression),
      'fr',
      field('right', $._expression)
    )),
  }
});
