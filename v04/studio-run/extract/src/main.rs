//! What the canon's Rust binding reads from source (I7 "Rust binding"): every `pub` signature by qualified owner
//! and name, the `contracts` attributes whose trailing message names an EARS item, and the tests with the comment
//! lines before them. `syn` 2 without expansion.
//!
//! stdin:  {"files": {path: {"module": "a::b", "text": "..."}}, "declared": ["pub fn f(x: u8) -> u8", ...]}
//! stdout: {"files": {path: {"signatures": [[path, sig]], "assertions": [[position, item]], "tests": [[name, [lines]]],
//!          "macros": [names of item macros], "error": null | text}}, "declared": [normal form or null]}
use proc_macro2::TokenStream;
use quote::{quote, ToTokens};
use serde_json::{json, Map, Value};
use std::io::Read;
use syn::{Attribute, FnArg, ImplItem, Item, Signature, TraitItem, Visibility};

fn squeeze(t: TokenStream) -> String {
    t.to_string().split_whitespace().collect::<Vec<_>>().join(" ")
}

fn public(v: &Visibility) -> bool {
    matches!(v, Visibility::Public(_))
}

/// Visibility, name, generics, ordered parameter types and result. Parameter names are left out, as the binding's
/// equality has it: a parameter is written as `_: Type`.
fn function(vis: &Visibility, sig: &Signature) -> String {
    let (c, a, u, name, gen) = (&sig.constness, &sig.asyncness, &sig.unsafety, &sig.ident, &sig.generics);
    let whr = &sig.generics.where_clause;
    let args: Vec<TokenStream> = sig.inputs.iter().map(|x| match x {
        FnArg::Receiver(r) => { let mut r = r.clone(); r.attrs.clear(); quote!(#r) }
        FnArg::Typed(t) => { let ty = &t.ty; quote!(_: #ty) }
    }).collect();
    let out = &sig.output;
    squeeze(quote!(#vis #c #a #u fn #name #gen (#(#args),*) #out #whr))
}

struct Found { sigs: Vec<(String, String)>, asserts: Vec<(String, String)>, tests: Vec<(String, Vec<String>)>, macros: Vec<String> }

fn join(m: &str, n: &str) -> String {
    if m.is_empty() { n.to_string() } else { format!("{m}::{n}") }
}

/// The item a contract names: the last string literal of `requires`, `ensures` or `invariant`, where it is an item ID.
fn contract(a: &Attribute) -> Option<String> {
    let name = a.path().segments.last()?.ident.to_string();
    if !["requires", "ensures", "invariant"].contains(&name.trim_start_matches("debug_").trim_start_matches("test_")) { return None; }
    let list = a.meta.require_list().ok()?;
    let last = list.tokens.clone().into_iter().last()?;
    let text = last.to_string();
    let id = text.strip_prefix('"')?.strip_suffix('"')?;
    let (p, n) = id.split_once('-')?;
    (p.chars().all(|c| c.is_ascii_uppercase()) && n.len() >= 3 && n.chars().all(|c| c.is_ascii_digit())).then(|| id.to_string())
}

fn is_test(attrs: &[Attribute]) -> bool {
    attrs.iter().any(|a| a.path().segments.last().map(|s| s.ident == "test").unwrap_or(false))
}

/// The unbroken run of comment and attribute lines around the test's attributes, down to its name.
fn lead(lines: &[&str], attrs: &[Attribute], name_line: usize) -> Vec<String> {
    let first = attrs.iter().map(|a| a.pound_token.spans[0].start().line).min().unwrap_or(name_line);
    let mut from = first;
    while from > 1 && { let s = lines[from - 2].trim(); s.starts_with("//") || s.starts_with("#[") } { from -= 1; }
    lines[from - 1..name_line].iter().map(|l| l.trim().to_string()).collect()
}

fn walk(items: &[Item], module: &str, lines: &[&str], out: &mut Found) {
    let note = |attrs: &[Attribute], at: String, out: &mut Found| for a in attrs { if let Some(k) = contract(a) { out.asserts.push((at.clone(), k)); } };
    for i in items {
        match i {
            Item::Fn(f) => {
                let at = join(module, &f.sig.ident.to_string());
                if is_test(&f.attrs) { out.tests.push((at.clone(), lead(lines, &f.attrs, f.sig.ident.span().start().line))); }
                note(&f.attrs, at.clone(), out);
                if public(&f.vis) { out.sigs.push((at, function(&f.vis, &f.sig))); }
            }
            Item::Struct(s) => if public(&s.vis) { let (v, n, g) = (&s.vis, &s.ident, &s.generics); out.sigs.push((join(module, &n.to_string()), squeeze(quote!(#v struct #n #g)))); },
            Item::Enum(s) => if public(&s.vis) { let (v, n, g) = (&s.vis, &s.ident, &s.generics); out.sigs.push((join(module, &n.to_string()), squeeze(quote!(#v enum #n #g)))); },
            Item::Union(s) => if public(&s.vis) { let (v, n, g) = (&s.vis, &s.ident, &s.generics); out.sigs.push((join(module, &n.to_string()), squeeze(quote!(#v union #n #g)))); },
            Item::Type(s) => if public(&s.vis) { let (v, n, g, t) = (&s.vis, &s.ident, &s.generics, &s.ty); out.sigs.push((join(module, &n.to_string()), squeeze(quote!(#v type #n #g = #t)))); },
            Item::Const(s) => if public(&s.vis) { let (v, n, t) = (&s.vis, &s.ident, &s.ty); out.sigs.push((join(module, &n.to_string()), squeeze(quote!(#v const #n : #t)))); },
            Item::Static(s) => if public(&s.vis) { let (v, m, n, t) = (&s.vis, &s.mutability, &s.ident, &s.ty); out.sigs.push((join(module, &n.to_string()), squeeze(quote!(#v static #m #n : #t)))); },
            Item::Trait(s) => {
                let (v, n, g) = (&s.vis, &s.ident, &s.generics);
                let at = join(module, &n.to_string());
                if public(v) {
                    out.sigs.push((at.clone(), squeeze(quote!(#v trait #n #g))));
                    for x in &s.items { if let TraitItem::Fn(f) = x { out.sigs.push((join(&at, &f.sig.ident.to_string()), function(v, &f.sig))); } }
                }
                for x in &s.items { if let TraitItem::Fn(f) = x { note(&f.attrs, join(&at, &f.sig.ident.to_string()), out); } }
            }
            Item::Impl(s) => {
                let owner = match &*s.self_ty { syn::Type::Path(p) => p.path.segments.last().map(|x| x.ident.to_string()).unwrap_or_default(), t => squeeze(t.to_token_stream()) };
                let at = join(module, &owner);
                note(&s.attrs, at.clone(), out);
                for x in &s.items { match x {
                    ImplItem::Fn(f) => { let p = join(&at, &f.sig.ident.to_string()); note(&f.attrs, p.clone(), out); if public(&f.vis) { out.sigs.push((p, function(&f.vis, &f.sig))); } }
                    ImplItem::Const(c) if public(&c.vis) => { let (v, n, t) = (&c.vis, &c.ident, &c.ty); out.sigs.push((join(&at, &n.to_string()), squeeze(quote!(#v const #n : #t)))); }
                    _ => {} } }
            }
            Item::Mod(m) => if let Some((_, inner)) = &m.content { walk(inner, &join(module, &m.ident.to_string()), lines, out); },
            Item::Macro(m) => out.macros.push(m.mac.path.segments.last().map(|s| s.ident.to_string()).unwrap_or_default()),
            _ => {}
        }
    }
}

/// A declared signature in the same normal form: the text is read as an item with an empty body.
fn normal(text: &str) -> Option<String> {
    let t = text.trim().trim_end_matches(';').trim();
    for tail in [" {}", ";", " { todo!() }", " = 0;"] {
        if let Ok(f) = syn::parse_str::<syn::ImplItemFn>(&format!("{t}{tail}")) { return Some(function(&f.vis, &f.sig)); }
        if let Ok(i) = syn::parse_str::<Item>(&format!("{t}{tail}")) {
            let mut f = Found { sigs: vec![], asserts: vec![], tests: vec![], macros: vec![] };
            walk(&[i], "", &[], &mut f);
            if let Some((_, s)) = f.sigs.first() { return Some(s.clone()); }
        }
    }
    None
}

fn main() {
    let mut text = String::new();
    std::io::stdin().read_to_string(&mut text).expect("stdin");
    let input: Value = serde_json::from_str(&text).expect("JSON");
    let mut files = Map::new();
    for (path, f) in input["files"].as_object().expect("files") {
        let (module, src) = (f["module"].as_str().unwrap_or(""), f["text"].as_str().unwrap_or(""));
        let lines: Vec<&str> = src.lines().collect();
        let mut out = Found { sigs: vec![], asserts: vec![], tests: vec![], macros: vec![] };
        let error = match syn::parse_file(src) { Ok(t) => { walk(&t.items, module, &lines, &mut out); None } Err(e) => Some(format!("{e} at line {}", e.span().start().line)) };
        files.insert(path.clone(), json!({"signatures": out.sigs, "assertions": out.asserts, "tests": out.tests, "macros": out.macros, "error": error}));
    }
    let declared: Vec<Value> = input["declared"].as_array().map(|a| a.iter().map(|s| normal(s.as_str().unwrap_or("")).map(Value::from).unwrap_or(Value::Null)).collect()).unwrap_or_default();
    println!("{}", json!({"files": files, "declared": declared}));
}
