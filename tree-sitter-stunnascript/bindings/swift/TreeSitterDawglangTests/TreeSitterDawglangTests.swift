import XCTest
import SwiftTreeSitter
import TreeSitterStunnaScript

final class TreeSitterStunnaScriptTests: XCTestCase {
    func testCanLoadGrammar() throws {
        let parser = Parser()
        let language = Language(language: tree_sitter_stunnascript())
        XCTAssertNoThrow(try parser.setLanguage(language),
                         "Error loading Dawg Lang grammar")
    }
}
