package tree_sitter_stunnascript_test

import (
	"testing"

	tree_sitter "github.com/tree-sitter/go-tree-sitter"
	tree_sitter_stunnascript "github.com/tree-sitter/tree-sitter-stunnascript/bindings/go"
)

func TestCanLoadGrammar(t *testing.T) {
	language := tree_sitter.NewLanguage(tree_sitter_stunnascript.Language())
	if language == nil {
		t.Errorf("Error loading Dawg Lang grammar")
	}
}
